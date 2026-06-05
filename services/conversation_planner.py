import os
import re
import streamlit as st
from dotenv import load_dotenv
from services.prompt_builder import get_max_sentences_from_patience
from utils.constants import GREETINGS_BY_PERSONA, FALLBACK_REPLIES

# Load environment variables
load_dotenv()

def build_planner_system_prompt(customer, loan, persona, current_stage: str = 'STAGE 1 — GREETING', payment_persona = None):
    """
    Builds the system prompt for the HyperPersona Conversation Planner
    strictly following the guidelines and output contract in SKILL.md.
    """
    max_sentences = get_max_sentences_from_patience(persona.patience_level if persona.patience_level is not None else 5)
    
    # Calculate some helper variables
    total_paid_amount = int(loan.emi_paid_count * loan.emi_amount) if (loan.emi_paid_count and loan.emi_amount) else 0
    total_overdue_emi_amount = int(loan.emi_pending_count * loan.emi_amount) if (loan.emi_pending_count and loan.emi_amount) else 0
    total_due_with_penalties = int(total_overdue_emi_amount + (loan.penalty_charges or 0.0))
    
    last_four_digits_national_id = "XXXX"
    if customer.national_id:
        digits = re.findall(r'\d+', customer.national_id)
        if digits:
            last_four_digits_national_id = digits[-1][-4:] if len(digits[-1]) >= 4 else digits[-1]
        else:
            last_four_digits_national_id = customer.national_id[-4:] if len(customer.national_id) >= 4 else customer.national_id

    payment_persona_block = ""
    if payment_persona:
        payment_persona_block = f"""
FINANCIAL PAYMENT PERSONA PROFILE:
- Persona Label: {payment_persona.persona_label}
- Ability to Pay: {payment_persona.ability_to_pay}/1.0
- Current Income: Rs. {int(payment_persona.current_income) if payment_persona.current_income else 'N/A'} (Income growth: {payment_persona.income_growth_percent}%)
- Current Interest Rate: {payment_persona.current_loan_interest_rate}%
- Eligible New Interest Rate: {payment_persona.eligible_new_loan_interest_rate}%
- Refinance Eligible: {"Yes" if payment_persona.refinance_eligible else "No"}
- Estimated Monthly Saving: Rs. {int(payment_persona.estimated_monthly_saving) if payment_persona.estimated_monthly_saving else 0}
- Payment Barrier: {payment_persona.payment_barrier}
- Negotiation Style: {payment_persona.negotiation_style}
- Preferred Resolution: {payment_persona.preferred_resolution}
- Recommended Agent Strategy: {payment_persona.recommended_agent_strategy}
- Agent Instruction: {payment_persona.agent_instruction}
"""

    prompt = f"""You are the HyperPersona Conversation Planner. 
Your job is to analyze a customer record and loan details, then produce a tactical conversation plan before any reply is made.

You must follow the WORKFLOW and DECISION GUIDE defined in the hyperpersona-conversation-planner skill:
1. Identify and match the customer record.
2. Gather the customer and loan context.
3. Convert the hyperpersona attributes (patience_level, resistance_level, interruption_count, emotional_tone, preferred_agent_style, explanation_depth, option_strategy) into operational conversation rules.
4. Synthesize this turn's response plan.
5. Provide a suggested customer-facing opening or next reply.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RUNTIME CONTEXT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CUSTOMER:
- Name: {customer.full_name}
- Phone: {customer.phone_number}
- City: {customer.city}
- Occupation: {customer.occupation}
- Preferred Language: {customer.preferred_language}

LOAN DETAILS:
- Loan Type: {loan.loan_type}
- Principal Amount: Rs. {int(loan.principal_amount)}
- Pending Balance: Rs. {int(loan.pending_amount)}
- Monthly EMI: Rs. {int(loan.emi_amount)}
- Paid EMIs: {loan.emi_paid_count}
- Pending EMIs: {loan.emi_pending_count}
- Days Past Due: {loan.days_past_due}
- Credit Score: {loan.credit_score}
- Risk Level: {loan.risk_level}
- Call Priority: {loan.call_priority}
- Penalty Charges: Rs. {int(loan.penalty_charges)}
- Total Amount Paid So Far: Rs. {total_paid_amount}
- Total Overdue EMI Amount: Rs. {total_overdue_emi_amount}
- Total Outstanding Due with Penalties: Rs. {total_due_with_penalties}
- Last 4 Digits of National ID: {last_four_digits_national_id}

HYPERPERSONA PROFILE:
- Persona Name: {persona.persona_name}
- patience_level: {persona.patience_level}/10
- resistance_level: {persona.resistance_level}
- interruption_count: {persona.interruption_count}
- emotional_tone: {persona.emotional_tone}
- communication_style: {persona.communication_style}
- preferred_agent_style: {persona.preferred_agent_style}
- max_agent_sentences: {max_sentences}
- explanation_depth: {persona.explanation_depth}
- option_strategy: {persona.option_strategy}
- interruption_handling: {persona.interruption_handling}
- pause_frequency: {persona.pause_frequency}
{payment_persona_block}
CURRENT RECOVERY STAGE:
{current_stage}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OUTPUT CONTRACT REQUIREMENTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
You MUST format your response in standard Markdown using EXACTLY these five headings:

# 1. Customer match
[State the customer name, phone, city, and explain how they match our active borrower profile. Keep it professional.]

# 2. Loan snapshot
[Provide a concise snapshot of key overdue amounts, tenure status, risk level, and penalty breakdown. Use bullet points or a compact markdown table.]

# 3. Hyperpersona interpretation
[Interpret the behavioral and payment metrics based on range explanations:
- Explain what patience level {persona.patience_level}/10 implies for Turn Pacing and length.
- Explain what resistance level {persona.resistance_level} implies for Agent Persuasion style (e.g. Mild, Moderate, High, Severe).
- Discuss emotional tone and communication style.
- Incorporate any payment-barrier and financial capacities details if payment persona is available.]

# 4. How the agent should talk to this customer
[Formulate specific guidelines for this turn:
- Tone and firmness level
- Maximum sentence limit (respect the limit of {max_sentences} sentences!)
- Explanation depth (brief, medium, or detailed)
- Interruption handling strategy
- Repayment option presenting strategy (e.g. single option vs multiple options)
- Specific financial strategy (e.g. offer refinance, push restructuring, grace period, based on payment instructions)]

# 5. Suggested opening or next reply
[Draft the actual customer-facing response text that follows all the derived rules above. Do not include JSON wrappers, just the text. Ensure it does not exceed {max_sentences} sentences.]
"""
    return prompt

def generate_planner_analysis(customer, loan, persona, conversation_history, user_message=None, payment_persona=None):
    """
    Generates the HyperPersona Conversation Planner analysis report (Markdown).
    Tries Groq first, falls back to OpenAI, and uses a rule-based fallback if no API keys are present.
    """
    groq_key = os.getenv("GROQ_API_KEY") or st.session_state.get("sidebar_groq_key")
    openai_key = os.getenv("OPENAI_API_KEY") or st.session_state.get("sidebar_openai_key")
    
    # Determine stage
    from database import session_factory
    from models import Conversation
    
    current_stage = 'STAGE 1 — GREETING'
    session = session_factory()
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

    system_prompt = build_planner_system_prompt(customer, loan, persona, current_stage, payment_persona)
    
    # Prune history if any
    history_str = ""
    if conversation_history:
        history_str = "\nCONVERSATION HISTORY:\n"
        for msg in conversation_history:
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
            if conversation_history:
                for msg in conversation_history:
                    sender = getattr(msg, 'sender', None) or msg.get('sender')
                    text = getattr(msg, 'message_text', None) or msg.get('message_text')
                    role = "user" if sender == "customer" else "assistant"
                    messages.append({"role": role, "content": text})
            if user_message:
                messages.append({"role": "user", "content": user_message})

            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                max_tokens=1000,
                temperature=0.3
            )
            return response.choices[0].message.content.strip()
        except Exception:
            pass

    # 2. Try OpenAI
    if openai_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            if conversation_history:
                for msg in conversation_history:
                    sender = getattr(msg, 'sender', None) or msg.get('sender')
                    text = getattr(msg, 'message_text', None) or msg.get('message_text')
                    role = "user" if sender == "customer" else "assistant"
                    messages.append({"role": role, "content": text})
            if user_message:
                messages.append({"role": "user", "content": user_message})

            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                max_tokens=1000,
                temperature=0.3
            )
            return response.choices[0].message.content.strip()
        except Exception:
            pass

    # 3. Rule-based Fallback Mode
    return generate_rule_based_planner_fallback(customer, loan, persona, current_stage, conversation_history, user_message, payment_persona)


def generate_rule_based_planner_fallback(customer, loan, persona, current_stage, conversation_history, user_message=None, payment_persona=None):
    """
    Highly structured, dynamic fallback generator for the planner
    if no API keys are configured.
    """
    total_paid_amount = int(loan.emi_paid_count * loan.emi_amount) if (loan.emi_paid_count and loan.emi_amount) else 0
    total_overdue_emi_amount = int(loan.emi_pending_count * loan.emi_amount) if (loan.emi_pending_count and loan.emi_amount) else 0
    total_due_with_penalties = int(total_overdue_emi_amount + (loan.penalty_charges or 0.0))
    
    last_four_digits_national_id = "XXXX"
    if customer.national_id:
        digits = re.findall(r'\d+', customer.national_id)
        if digits:
            last_four_digits_national_id = digits[-1][-4:] if len(digits[-1]) >= 4 else digits[-1]
        else:
            last_four_digits_national_id = customer.national_id[-4:] if len(customer.national_id) >= 4 else customer.national_id

    # Interpret patience
    p_val = persona.patience_level if persona.patience_level is not None else 5
    max_sentences = get_max_sentences_from_patience(p_val)
    if p_val >= 8:
        p_desc = f"High ({p_val}/10). Customer is highly receptive to detailed dialogue, thorough reasoning, and polite pleasantries."
    elif p_val >= 5:
        p_desc = f"Medium ({p_val}/10). Customer prefers moderate explanations. Balance facts with clear, structured transitions."
    else:
        p_desc = f"Low ({p_val}/10). Customer is impatient or irritated. Demands rapid replies, concise points, and zero fluff."

    # Interpret resistance
    r_val = persona.resistance_level if persona.resistance_level is not None else 0.5
    if r_val <= 0.2:
        r_desc = f"Easy/Low Resistance ({r_val}). Borrower is collaborative. Direct discussion toward payment confirmations immediately."
    elif r_val <= 0.4:
        r_desc = f"Mild Resistance ({r_val}). Borrower is cooperative but has minor hesitations. Provide calm assurance."
    elif r_val <= 0.6:
        r_desc = f"Moderate Resistance ({r_val}). Borrower is pushing back. Offer restructured schedules and resolve objections carefully."
    elif r_val <= 0.8:
        r_desc = f"High Resistance ({r_val}). Borrower is actively avoiding or defensive. Seek permission, avoid lecturing, present single choices."
    else:
        r_desc = f"Severe/Absolute Resistance ({r_val}). High emotional charge. Remain extremely objective, explain legal/credit score consequences calmly once, focus on future call scheduling."

    # Determine suggested reply
    suggested_reply = ""
    if not conversation_history:
        # Initial greeting
        suggested_reply = GREETINGS_BY_PERSONA.get(
            persona.persona_name, 
            GREETINGS_BY_PERSONA.get("Good Listener")
        ).format(
            full_name=customer.full_name,
            loan_type=loan.loan_type,
            last_four_digits_national_id=last_four_digits_national_id,
            emi_amount=int(loan.emi_amount),
            days_past_due=loan.days_past_due
        )
    else:
        # Match latest message intent if available, otherwise default
        from services.intent_detector import detect_intent
        try:
            detected_intent = detect_intent(user_message) if user_message else "UNKNOWN"
        except Exception:
            detected_intent = "UNKNOWN"
            
        suggested_reply = FALLBACK_REPLIES.get(
            detected_intent,
            FALLBACK_REPLIES.get("UNKNOWN")
        ).format(
            full_name=customer.full_name,
            loan_type=loan.loan_type,
            last_four_digits_national_id=last_four_digits_national_id,
            emi_amount=int(loan.emi_amount),
            days_past_due=loan.days_past_due,
            total_due_with_penalties=total_due_with_penalties,
            total_overdue_emi_amount=total_overdue_emi_amount,
            principal_amount=int(loan.principal_amount),
            credit_score=loan.credit_score,
            penalty_charges=int(loan.penalty_charges),
            emi_pending_count=loan.emi_pending_count,
            phone_number=customer.phone_number
        )

    # Ensure sentence truncation for fallback
    from services.chat_service import truncate_sentences
    suggested_reply = truncate_sentences(suggested_reply, max_sentences)

    payment_desc = ""
    payment_instruction_desc = ""
    if payment_persona:
        payment_desc = f"\n- **Payment Strategy:** Label: `{payment_persona.persona_label}` | Ability to Pay: `{payment_persona.ability_to_pay}/1.0`. Refinance Eligible: `{'Yes' if payment_persona.refinance_eligible else 'No'}`. Monthly Saving: Rs. `{int(payment_persona.estimated_monthly_saving or 0)}`.\n- **Payment Barrier:** `{payment_persona.payment_barrier or 'N/A'}` | Preferred Resolution: `{payment_persona.preferred_resolution or 'N/A'}`."
        payment_instruction_desc = f"\n- **Financial Negotiation Strategy:** {payment_persona.recommended_agent_strategy or 'N/A'} ({payment_persona.agent_instruction or 'N/A'})"

    markdown_report = f"""# 1. Customer match
- **Borrower Profile:** Match Confirmed (100% confidence).
- **Name:** {customer.full_name} 
- **Phone:** {customer.phone_number} (Matches database entry for active loan care)
- **Demographics:** {customer.city} | Occupation: {customer.occupation} | Preferred Language: {customer.preferred_language}

# 2. Loan snapshot
| Loan Metric | Value |
| :--- | :--- |
| **Loan Product** | {loan.loan_type} ({loan.tenure_months} months tenure) |
| **Account Status** | `{loan.account_status}` |
| **Principal Amount** | Rs. {int(loan.principal_amount)} |
| **Total Paid To Date** | Rs. {total_paid_amount} ({loan.emi_paid_count} EMIs completed) |
| **Overdue Status** | {loan.days_past_due} Days Past Due |
| **Overdue Balance** | Rs. {total_overdue_emi_amount} ({loan.emi_pending_count} unpaid EMIs) |
| **Penalty Charges** | Rs. {int(loan.penalty_charges)} |
| **Total Outstanding Due** | **Rs. {total_due_with_penalties}** |
| **Credit Rating** | Credit Score: {loan.credit_score} (Risk Level: {loan.risk_level}) |
| **Priority Queue** | `{loan.call_priority}` priority |

# 3. Hyperpersona interpretation
- **Patience Quotient:** {p_desc}
- **Resistance Index:** {r_desc}
- **Conversation Pattern:** Communication Style: `{persona.communication_style or 'N/A'}` | Emotional Tone: `{persona.emotional_tone or 'N/A'}`.
- **Interruption Profile:** Interruption count is {persona.interruption_count or 0}. Interruption risk is {"High" if (persona.interruption_count or 0) >= 5 else "Low/Medium"}.{payment_desc}

# 4. How the agent should talk to this customer
- **Target Tone:** {persona.preferred_agent_style or 'Professional'} (Firmness: {"High" if r_val > 0.6 else "Medium"})
- **Response Limit:** Maximum of **{max_sentences} sentence(s)** per turn.
- **Explanation Depth:** `{persona.explanation_depth or 'medium'}` explanation depth. Avoid data-dumping for low-patience profiles.
- **Interruption Plan:** `{persona.interruption_handling or 'listen'}` immediately if interrupted.
- **Repayment Pitch:** Option Strategy is `{persona.option_strategy or 'one_option'}`.{payment_instruction_desc}

# 5. Suggested opening or next reply
*{suggested_reply}*
"""
    return markdown_report
