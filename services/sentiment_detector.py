import os
import streamlit as st
from dotenv import load_dotenv
from utils.constants import SENTIMENTS

# Load environment variables
load_dotenv()

def detect_sentiment(message: str) -> str:
    """
    Classify the customer's sentiment using Gemini or OpenAI LLM.
    You MUST select exactly one label from this list:
    positive, neutral, negative, angry, frustrated, stressed, hopeful.
    """
    if not message or not message.strip():
        return "neutral"
        
    cleaned_message = message.strip()
    
    groq_key = os.getenv("GROQ_API_KEY") or st.session_state.get("sidebar_groq_key")
    openai_key = os.getenv("OPENAI_API_KEY") or st.session_state.get("sidebar_openai_key")
    
    if not groq_key and not openai_key:
        raise ValueError("API Key is missing for Sentiment Detection.")
        
    # 1. Try Groq API
    if groq_key:
        try:
            from groq import Groq
            client = Groq(api_key=groq_key)
            model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
            
            prompt = f"""
            Analyze the following loan customer message and classify their emotional sentiment.
            You MUST select exactly one label from this list:
            {", ".join(SENTIMENTS)}
            
            Customer message: "{cleaned_message}"
            
            Rules:
            - If they sound polite, cooperative, or agree to pay: positive
            - If they have a standard factual tone, asking basic questions: neutral
            - If they refuse, disagree, or express mild complaints: negative
            - If they are highly irritated, shouting, using uppercase, or complaining about harassment: angry
            - If they express deep irritation, impatience, or annoyance: frustrated
            - If they explain difficult life conditions, health crises, job loss, or feel anxious: stressed
            - If they are optimistic about getting money soon, trying their best, or promising payment: hopeful
            
            Respond with ONLY the exact classified label as a lowercase raw string. No markdown, no quotes, no explanation.
            """
            
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful sentiment classifier. Respond with only the class name."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                max_tokens=10
            )
            result = response.choices[0].message.content.strip().lower()
            
            for s in SENTIMENTS:
                if s in result:
                    return s
            if result in SENTIMENTS:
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
            
            prompt = f"Classify the sentiment of this message into one of these: {', '.join(SENTIMENTS)}.\nMessage: \"{cleaned_message}\"\nRespond with only the lowercase sentiment name."
            
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful sentiment classifier. Respond with only the class name."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                max_tokens=10
            )
            result = response.choices[0].message.content.strip().lower()
            for s in SENTIMENTS:
                if s in result:
                    return s
        except Exception as e:
            raise e
            
    raise ValueError("Failed to detect sentiment from configured LLM APIs.")
