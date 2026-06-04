import os
import re
import json
import streamlit as st
from dotenv import load_dotenv
from services.prompt_builder import build_system_prompt, get_max_sentences_from_patience
from database import session_factory
from models import Conversation
from repositories.conversation_repo import update_conversation_stage

# Load environment variables
load_dotenv()

def truncate_sentences(text: str, max_sentences: int) -> str:
    """
    Guarantees the text does not exceed the specified number of sentences
    by splitting on punctuation and taking the first N sentences.
    Common abbreviations (like Rs., Mr., Ms., Dr.) are ignored as sentence boundaries.
    """
    if not text or max_sentences <= 0:
        return text
    
    # Split text into sentences using lookbehind for . ! ? followed by space or end,
    # but ignore common abbreviations using negative lookbehinds that include the period.
    pattern = r'(?<!\b[Rr]s\.)(?<!\b[Mm]r\.)(?<!\b[Mm]s\.)(?<!\b[Dd]r\.)(?<=[.!?])\s+'
    sentences = re.split(pattern, text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if len(sentences) <= max_sentences:
        return text
    
    return " ".join(sentences[:max_sentences])


def generate_chatbot_reply(customer, loan, persona, conversation_history, user_message=None, payment_persona=None):
    """
    Generates a personalized collection chatbot response using Gemini or OpenAI LLM.
    Guided strictly by the Master System Prompt rules and current workflow stage.
    Raises ValueError if no API keys are supplied.
    """
    # Fetch keys from environment or Streamlit session state (for sidebar input)
    groq_key = os.getenv("GROQ_API_KEY") or st.session_state.get("sidebar_groq_key")
    openai_key = os.getenv("OPENAI_API_KEY") or st.session_state.get("sidebar_openai_key")
    max_sentences = get_max_sentences_from_patience(persona.patience_level if persona.patience_level is not None else 5)

    # Load LLM Configuration Parameters
    max_output_tokens = int(os.getenv("LLM_MAX_OUTPUT_TOKENS", "500"))
    max_input_tokens = int(os.getenv("LLM_MAX_INPUT_TOKENS", "4096"))
    temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))

    if not groq_key and not openai_key:
        raise ValueError("API Key is missing. Please configure GROQ_API_KEY or OPENAI_API_KEY in your .env file or input it in the sidebar.")

    # Fetch active conversation and current stage from database
    session = session_factory()
    active_conv = None
    current_stage = 'STAGE 1 — GREETING'
    try:
        active_conv = session.query(Conversation).filter(
            Conversation.customer_id == customer.customer_id,
            Conversation.status == 'IN_PROGRESS'
        ).order_by(Conversation.conversation_id.desc()).first()
        if active_conv and active_conv.current_stage:
            current_stage = active_conv.current_stage
    except Exception:
        pass
    finally:
        session.close()

    system_prompt = build_system_prompt(customer, loan, persona, current_stage, payment_persona)
    
    # Estimate token count (approx. characters divided by 4) to manage input budget
    def estimate_tokens(text: str) -> int:
        return len(text) // 4

    # Copy list to prune it safely
    history_list = list(conversation_history) if conversation_history else []

    # Prune oldest history messages if the combined prompt exceeds max_input_tokens
    while history_list:
        temp_history_str = "\nCONVERSATION HISTORY:\n"
        for msg in history_list:
            sender = getattr(msg, 'sender', None) or msg.get('sender')
            text = getattr(msg, 'message_text', None) or msg.get('message_text')
            role_label = "Customer" if sender == "customer" else "Agent"
            temp_history_str += f"{role_label}: {text}\n"
        
        draft = f"{system_prompt}\n{temp_history_str}"
        if user_message:
            draft += f"Customer: {user_message}\nAgent:"
            
        if estimate_tokens(draft) <= max_input_tokens:
            break
        else:
            history_list.pop(0) # Remove oldest message

    # Format the final pruned history
    history_str = ""
    if history_list:
        history_str = "\nCONVERSATION HISTORY:\n"
        for msg in history_list:
            sender = getattr(msg, 'sender', None) or msg.get('sender')
            text = getattr(msg, 'message_text', None) or msg.get('message_text')
            role_label = "Customer" if sender == "customer" else "Agent"
            history_str += f"{role_label}: {text}\n"
    
    if user_message:
        history_str += f"Customer: {user_message}\n"
        history_str += "Agent:"
        
    full_prompt = f"{system_prompt}\n{history_str}"
    
    # 1. Try Groq
    if groq_key:
        try:
            from groq import Groq
            client = Groq(api_key=groq_key)
            model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
            
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            
            # Build messages list using the pruned history
            if history_list:
                for msg in history_list:
                    sender = getattr(msg, 'sender', None) or msg.get('sender')
                    text = getattr(msg, 'message_text', None) or msg.get('message_text')
                    role = "user" if sender == "customer" else "assistant"
                    messages.append({"role": role, "content": text})
            
            if user_message:
                messages.append({"role": "user", "content": user_message})
                
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                response_format={"type": "json_object"},
                max_tokens=max_output_tokens,
                temperature=temperature
            )
            reply_raw = response.choices[0].message.content.strip()
            with open("debug_response.txt", "w") as f_dbg:
                f_dbg.write(f"=== GROQ ===\n{reply_raw}\n")
            try:
                data = json.loads(reply_raw)
            except Exception as parse_err:
                raise parse_err
            
            reply = data.get("reply", "").strip()
            next_stage = data.get("next_stage", current_stage).strip()
            
            # Update conversation stage in database
            if active_conv:
                db_sess = session_factory()
                try:
                    update_conversation_stage(db_sess, active_conv.conversation_id, next_stage)
                except Exception:
                    pass
                finally:
                    db_sess.close()
            
            return truncate_sentences(reply, max_sentences)
        except Exception as e:
            if not openai_key:
                raise e
            
    # 2. Try OpenAI
    if openai_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            
            # Build messages list using the pruned history
            if history_list:
                for msg in history_list:
                    sender = getattr(msg, 'sender', None) or msg.get('sender')
                    text = getattr(msg, 'message_text', None) or msg.get('message_text')
                    role = "user" if sender == "customer" else "assistant"
                    messages.append({"role": role, "content": text})
            
            if user_message:
                messages.append({"role": "user", "content": user_message})
                
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                response_format={"type": "json_object"},
                max_tokens=max_output_tokens,
                temperature=temperature
            )
            reply_raw = response.choices[0].message.content.strip()
            with open("debug_response.txt", "w") as f_dbg:
                f_dbg.write(f"=== OPENAI ===\n{reply_raw}\n")
            try:
                data = json.loads(reply_raw)
            except Exception as parse_err:
                raise parse_err
            
            reply = data.get("reply", "").strip()
            next_stage = data.get("next_stage", current_stage).strip()
            
            # Update conversation stage in database
            if active_conv:
                db_sess = session_factory()
                try:
                    update_conversation_stage(db_sess, active_conv.conversation_id, next_stage)
                except Exception:
                    pass
                finally:
                    db_sess.close()
            
            return truncate_sentences(reply, max_sentences)
        except Exception as e:
            raise e
            
    raise ValueError("Failed to generate response from configured LLM APIs.")
