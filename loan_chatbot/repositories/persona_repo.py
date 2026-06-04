from sqlalchemy.orm import Session
from models import HyperPersona

def get_persona_by_customer_id(session: Session, customer_id: int):
    """Retrieve the single hyper-persona associated with a customer_id."""
    return session.query(HyperPersona).filter(HyperPersona.customer_id == customer_id).first()
