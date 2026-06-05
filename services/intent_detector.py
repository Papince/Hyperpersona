import os
import streamlit as st
from dotenv import load_dotenv
from utils.constants import INTENTS

# Load environment variables
load_dotenv()

def detect_intent(message: str) -> str:
    """
    Classify the customer's intent using Gemini or OpenAI LLM.
    You MUST select exactly one label from this list:
    WANTS_TO_PAY, PARTIAL_PAYMENT, NEEDS_EXTENSION, CANNOT_PAY, LOST_JOB,
    MEDICAL_EMERGENCY, DISPUTES_AMOUNT, ALREADY_PAID, WANTS_HUMAN_AGENT,
    ANGRY, CONFUSED, UNKNOWN.
    """
    if not message or not message.strip():
        return "UNKNOWN"
        
    cleaned_message = message.strip()
    
    groq_key = os.getenv("GROQ_API_KEY") or st.session_state.get("sidebar_groq_key")
    openai_key = os.getenv("OPENAI_API_KEY") or st.session_state.get("sidebar_openai_key")
    
    if not groq_key and not openai_key:
        raise ValueError("API Key is missing for Intent Detection.")
        
    # 1. Try Groq API
    if groq_key:
        try:
            from groq import Groq
            client = Groq(api_key=groq_key)
            model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
            
            prompt = f"""
            Analyze the following loan customer message and classify their primary intent.
            You MUST select exactly one label from this list:
            {", ".join(INTENTS)}
            
            Customer message: "{cleaned_message}"
            
            Rules:
            - If they mention paying, wanting to clear, or arranging funds: WANTS_TO_PAY
            - If they can only pay a portion or ask about paying in parts: PARTIAL_PAYMENT
            - If they ask for more time, an extension, or to pay later: NEEDS_EXTENSION
            - If they flatly state they cannot pay, have no money: CANNOT_PAY
            - If they lost their job, got laid off, or are unemployed: LOST_JOB
            - If they mention medical issues, illness, hospitals, surgeries, or doctor: MEDICAL_EMERGENCY
            - If they claim the amount is wrong, dispute penalty fees, or complain about rates: DISPUTES_AMOUNT
            - If they say they already transferred or paid the amount: ALREADY_PAID
            - If they demand to speak to a real person, agent, representative, or manager: WANTS_HUMAN_AGENT
            - If they are highly irritated, venting, or complaining about harassment: ANGRY
            - If they don't understand the loan terms, ask for explanation, or express confusion: CONFUSED
            - If it does not fit any of the above: UNKNOWN
            
            Respond with ONLY the exact classified label as a raw string. No markdown, no quotes, no explanation.
            """
            
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful classifier. Respond with only the class name."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                max_tokens=10
            )
            result = response.choices[0].message.content.strip().upper()
            
            # Clean up the output in case it included markdown or quotes
            for intent in INTENTS:
                if intent in result:
                    return intent
            if result in INTENTS:
                return result
        except Exception as e:
            if not openai_key:
                raise e

    # 2. Try OpenAI API
    if openai_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            
            prompt = f"Classify this customer's loan collection message into one of these intents: {', '.join(INTENTS)}.\nMessage: \"{cleaned_message}\"\nRespond with only the intent name."
            
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful classifier. Respond with only the class name."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                max_tokens=10
            )
            result = response.choices[0].message.content.strip().upper()
            for intent in INTENTS:
                if intent in result:
                    return intent
        except Exception as e:
            raise e
            
    raise ValueError("Failed to detect intent from configured LLM APIs.")
