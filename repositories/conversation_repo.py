import datetime
from sqlalchemy.orm import Session
from models import Conversation, Message, PaymentCommitment

def start_conversation(session: Session, customer_id: int, loan_id: int, hyperpersona_id: int, payment_persona_id: int = None):
    """Start a new loan collection conversation and store it in the database."""
    conversation = Conversation(
        customer_id=customer_id,
        loan_id=loan_id,
        hyperpersona_id=hyperpersona_id,
        payment_persona_id=payment_persona_id,
        status='IN_PROGRESS',
        current_stage='STAGE 1 — GREETING',
        started_at=datetime.datetime.utcnow()
    )
    session.add(conversation)
    session.commit()
    session.refresh(conversation)
    return conversation

def update_conversation_stage(session: Session, conversation_id: int, stage: str):
    """Update the current stage of a conversation."""
    conversation = session.query(Conversation).filter(Conversation.conversation_id == conversation_id).first()
    if conversation:
        conversation.current_stage = stage
        session.commit()
        session.refresh(conversation)
    return conversation

def add_message(session: Session, conversation_id: int, sender: str, message_text: str, detected_intent: str = None, sentiment: str = None):
    """Store an individual message in a conversation."""
    message = Message(
        conversation_id=conversation_id,
        sender=sender,
        message_text=message_text,
        detected_intent=detected_intent,
        sentiment=sentiment,
        created_at=datetime.datetime.utcnow()
    )
    session.add(message)
    session.commit()
    session.refresh(message)
    return message

def get_conversation_messages(session: Session, conversation_id: int):
    """Retrieve all messages belonging to a conversation ordered chronologically."""
    return session.query(Message).filter(Message.conversation_id == conversation_id).order_by(Message.message_id.asc()).all()

def end_conversation(session: Session, conversation_id: int, summary_data: dict):
    """
    Finalize a conversation: set its status to COMPLETED, record the session end, 
    and store summary metrics, next actions, and parsed payment intents.
    """
    conversation = session.query(Conversation).filter(Conversation.conversation_id == conversation_id).first()
    if not conversation:
        return None
    
    conversation.status = 'COMPLETED'
    conversation.ended_at = datetime.datetime.utcnow()
    
    # Store fields from summary generator JSON
    conversation.summary = summary_data.get("summary")
    conversation.payment_intent = summary_data.get("payment_intent", "unknown")
    conversation.missed_emi_reason = summary_data.get("missed_emi_reason")
    conversation.next_action = summary_data.get("next_action")
    
    # Handle parsing of dates and amounts
    promised_date = summary_data.get("promised_payment_date")
    if promised_date:
        if isinstance(promised_date, str):
            try:
                conversation.promised_payment_date = datetime.datetime.strptime(promised_date, "%Y-%m-%d").date()
            except ValueError:
                # If date is invalid format, skip or store None
                pass
        elif isinstance(promised_date, (datetime.date, datetime.datetime)):
            conversation.promised_payment_date = promised_date
            
    promised_amount = summary_data.get("promised_amount")
    if promised_amount is not None:
        try:
            conversation.promised_amount = float(promised_amount)
        except (ValueError, TypeError):
            pass
            
    session.commit()
    session.refresh(conversation)
    return conversation

def create_payment_commitment(session: Session, customer_id: int, loan_id: int, conversation_id: int, amount: float, date_obj):
    """Record an official repayment commitment for tracking purposes."""
    # Convert string to date object if needed
    final_date = date_obj
    if isinstance(date_obj, str):
        try:
            final_date = datetime.datetime.strptime(date_obj, "%Y-%m-%d").date()
        except ValueError:
            final_date = None

    commitment = PaymentCommitment(
        customer_id=customer_id,
        loan_id=loan_id,
        conversation_id=conversation_id,
        promised_amount=amount,
        promised_date=final_date,
        commitment_status='ACTIVE'
    )
    session.add(commitment)
    session.commit()
    session.refresh(commitment)
    return commitment
