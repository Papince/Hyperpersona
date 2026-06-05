from sqlalchemy.orm import Session
from models import Loan

def get_loan_by_customer_id(session: Session, customer_id: int):
    """Retrieve the single active loan associated with a customer_id."""
    return session.query(Loan).filter(Loan.customer_id == customer_id).first()
