import os
import json
import datetime
import re
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def parse_promised_amount(text: str, default_emi: float) -> float:
    """Helper to extract a numerical payment amount from text."""
    # Find numbers in text
    numbers = re.findall(r'\b\d{3,6}\b', text)
    if numbers:
        return float(numbers[0])
    return default_emi


def parse_promised_date(text: str) -> str:
    """Helper to extract a date string (YYYY-MM-DD) from text or estimate it."""
    # Look for exact date patterns like YYYY-MM-DD or DD-MM-YYYY
    match_iso = re.search(r'\b\d{4}-\d{2}-\d{2}\b', text)
    if match_iso:
        return match_iso.group(0)
    
    match_dmy = re.search(r'\b\d{2}-\d{2}-\d{4}\b', text)
    if match_dmy:
        try:
            # Convert to ISO format
            dt = datetime.datetime.strptime(match_dmy.group(0), "%d-%m-%Y")
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            pass
            
    # Simple semantic estimates
    msg = text.lower()
    today = datetime.date.today()
    if "today" in msg:
        return today.strftime("%Y-%m-%d")
    elif "tomorrow" in msg:
        return (today + datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    elif "next week" in msg or "7 days" in msg:
        return (today + datetime.timedelta(days=7)).strftime("%Y-%m-%d")
    elif "friday" in msg:
        # Find next Friday
        days_ahead = 4 - today.weekday()
        if days_ahead <= 0: # Already Friday or past
            days_ahead += 7
        return (today + datetime.timedelta(days=days_ahead)).strftime("%Y-%m-%d")
    elif "monday" in msg:
        days_ahead = 0 - today.weekday()
        if days_ahead <= 0:
            days_ahead += 7
        return (today + datetime.timedelta(days=days_ahead)).strftime("%Y-%m-%d")
        
    return ""


def generate_conversation_summary(conversation, messages) -> dict:
    """
    Evaluates the conversation record and message list to generate a structured 
    JSON summary including repayment commitments, next steps, and observed behavioral traits.
    Raises ValueError if no API keys are supplied.
    """
    if not messages:
        return {
            "summary": "Conversation completed. Customer was contacted regarding outstanding payments.",
            "missed_emi_reason": "Not specified",
            "payment_intent": "unknown",
            "promised_payment_date": "",
            "promised_amount": "",
            "sentiment": "neutral",
            "risk_assessment": "Medium",
            "next_action": "Follow up",
            "observed_persona": {
                "patience": 5,
                "resistance": 0.5,
                "interruptions": 0,
                "emotion": "neutral"
            },
            "behavioural_persona_summary": "No communication observed.",
            "payment_persona_summary": "No financial strategy discussed.",
            "refinance_discussed": False,
            "refinance_offer_interest_rate": None,
            "estimated_monthly_saving": None,
            "customer_response_to_refinance": "none",
            "final_payment_resolution": "none"
        }

    # Compile the chat log for analysis
    chat_log = []
    for msg in messages:
        sender_label = "Customer" if msg.sender == "customer" else "Agent"
        chat_log.append(f"{sender_label}: {msg.message_text}")
                
    chat_transcript = "\n".join(chat_log)
    
    groq_key = os.getenv("GROQ_API_KEY") or st.session_state.get("sidebar_groq_key")
    openai_key = os.getenv("OPENAI_API_KEY") or st.session_state.get("sidebar_openai_key")
    
    max_output_tokens = int(os.getenv("LLM_MAX_OUTPUT_TOKENS", "1000"))
    
    if not groq_key and not openai_key:
        raise ValueError("API Key is missing for Summary Generation.")

    def ensure_defaults(data):
        if "behavioural_persona_summary" not in data:
            data["behavioural_persona_summary"] = data.get("summary", "")
        if "payment_persona_summary" not in data:
            data["payment_persona_summary"] = "N/A"
        if "refinance_discussed" not in data:
            data["refinance_discussed"] = False
        if "refinance_offer_interest_rate" not in data:
            data["refinance_offer_interest_rate"] = None
        if "estimated_monthly_saving" not in data:
            data["estimated_monthly_saving"] = None
        if "customer_response_to_refinance" not in data:
            data["customer_response_to_refinance"] = "none"
        if "final_payment_resolution" not in data:
            p_intent = data.get("payment_intent", "unknown")
            if p_intent == "promised":
                data["final_payment_resolution"] = "full_promise"
            elif p_intent == "partial":
                data["final_payment_resolution"] = "partial_promise"
            else:
                data["final_payment_resolution"] = "none"
        return data
        
    # 1. Try Groq API
    if groq_key:
        try:
            from groq import Groq
            client = Groq(api_key=groq_key)
            model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
            
            prompt = f"""
            Analyze the following transcript of a loan collection conversation and extract summary details.
            
            CONVERSATION TRANSCRIPT:
            {chat_transcript}
            """
            
            schema_instruction = """
            Provide your response as a valid JSON object matching the following schema. Return ONLY the JSON object.
            
            Schema:
            {
              "summary": "A concise 2-3 sentence overview of the conversation and results",
              "missed_emi_reason": "Brief description of why they missed the EMI (e.g., job loss, medical expense, or 'Not specified')",
              "payment_intent": "Must be exactly one of: 'promised', 'refused', 'partial', 'escalate', or 'unknown'",
              "promised_payment_date": "Date in YYYY-MM-DD format if they agreed to a date, otherwise empty string",
              "promised_amount": "Total numerical amount in Rs they promised to pay, or empty string if not promised",
              "sentiment": "Overall predominant sentiment of the customer: 'positive', 'neutral', 'negative', 'angry', 'frustrated', 'stressed', 'hopeful'",
              "risk_assessment": "Assessed collection risk: 'Low', 'Medium', or 'High' based on tone, delays, and willingness to pay",
              "next_action": "Recommended next step (e.g., 'Schedule collection call', 'Escalate to litigation', 'Initiate manual review')",
              "observed_persona": {
                "patience": 5, // Estimated patience level of the customer on a scale of 1-10 during this conversation
                "resistance": 0.5, // Estimated payment resistance level of the customer on a scale of 0.0-1.0 during this conversation
                "interruptions": 0, // Estimated count of times the customer interrupted or cut off the agent
                "emotion": "neutral" // Overall customer emotion: 'angry', 'frustrated', 'stressed', 'neutral', 'calm', etc.
              },
              "behavioural_persona_summary": "Detailed description of customer's behavioral style, tone, pace, and patience during the conversation",
              "payment_persona_summary": "Detailed description of customer's financial capacity, willingness to pay, income stability, and any financial objections or constraints raised",
              "refinance_discussed": false, // boolean: true if refinance or interest rate lowering was offered or discussed, else false
              "refinance_offer_interest_rate": null, // float or null: the offered refinance rate (e.g. 10.5) if discussed, else null
              "estimated_monthly_saving": null, // float or null: the monthly saving in Rs from refinancing (e.g. 1200) if discussed, else null
              "customer_response_to_refinance": "none", // Must be exactly one of: 'accepted', 'interested', 'refused', 'ignored', or 'none'
              "final_payment_resolution": "none" // Must be exactly one of: 'full_promise', 'partial_promise', 'extension', 'refinance', or 'none'
            }
            """
            
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a data extraction assistant. Output JSON only."},
                    {"role": "user", "content": f"{prompt}\n\n{schema_instruction}"}
                ],
                response_format={"type": "json_object"},
                max_tokens=max_output_tokens,
                temperature=0.0
            )
            data = json.loads(response.choices[0].message.content.strip())
            return ensure_defaults(data)
        except Exception as e:
            if not openai_key:
                raise e

    # 2. Try OpenAI API
    if openai_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            
            prompt = f"""
            Analyze the loan collection transcript and populate the summary JSON schema.
            TRANSCRIPT:
            {chat_transcript}
            """
            
            schema_instruction = """
            Return ONLY a JSON object with fields:
            {
              "summary": "...",
              "missed_emi_reason": "...",
              "payment_intent": "promised/refused/partial/escalate/unknown",
              "promised_payment_date": "YYYY-MM-DD or empty",
              "promised_amount": "numerical or empty",
              "sentiment": "...",
              "risk_assessment": "Low/Medium/High",
              "next_action": "...",
              "observed_persona": {
                "patience": 5,
                "resistance": 0.5,
                "interruptions": 0,
                "emotion": "neutral"
              },
              "behavioural_persona_summary": "Detailed description of customer's behavioral style, tone, pace, and patience during the conversation",
              "payment_persona_summary": "Detailed description of customer's financial capacity, willingness to pay, income stability, and any financial objections or constraints raised",
              "refinance_discussed": false, // boolean: true if refinance or interest rate lowering was offered or discussed, else false
              "refinance_offer_interest_rate": null, // float or null if not discussed
              "estimated_monthly_saving": null, // float or null if not discussed
              "customer_response_to_refinance": "accepted/interested/refused/ignored/none",
              "final_payment_resolution": "full_promise/partial_promise/extension/refinance/none"
            }
            """
            
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a data extraction assistant. Output JSON only."},
                    {"role": "user", "content": f"{prompt}\n\n{schema_instruction}"}
                ],
                response_format={"type": "json_object"},
                max_tokens=max_output_tokens,
                temperature=0.0
            )
            data = json.loads(response.choices[0].message.content.strip())
            return ensure_defaults(data)
        except Exception as e:
            raise e
            
    raise ValueError("Failed to generate conversation summary from configured LLM APIs.")
