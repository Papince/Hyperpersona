from sqlalchemy.orm import Session
from models import PaymentPersona

def get_payment_persona_by_customer_and_loan(db: Session, customer_id: int, loan_id: int):
    """Retrieve the primary payment persona for a specific customer and loan."""
    return db.query(PaymentPersona).filter(
        PaymentPersona.customer_id == customer_id,
        PaymentPersona.loan_id == loan_id
    ).first()

def get_payment_persona_by_id(db: Session, payment_persona_id: int):
    """Retrieve a specific payment persona by its ID."""
    return db.query(PaymentPersona).filter(
        PaymentPersona.payment_persona_id == payment_persona_id
    ).first()

def create_payment_persona(db: Session, data: dict):
    """Create and persist a new payment persona record."""
    payment_persona = PaymentPersona(**data)
    db.add(payment_persona)
    db.commit()
    db.refresh(payment_persona)
    return payment_persona

def update_payment_persona(db: Session, payment_persona_id: int, data: dict):
    """Update fields of an existing payment persona record."""
    payment_persona = get_payment_persona_by_id(db, payment_persona_id)
    if payment_persona:
        for key, value in data.items():
            if hasattr(payment_persona, key):
                setattr(payment_persona, key, value)
        db.commit()
        db.refresh(payment_persona)
    return payment_persona
