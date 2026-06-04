from sqlalchemy.orm import Session
from models import Customer

def get_all_customers(session: Session):
    """Retrieve all customers from the database."""
    return session.query(Customer).all()

def get_customer_by_id(session: Session, customer_id: int):
    """Retrieve a specific customer by their primary key ID."""
    return session.query(Customer).filter(Customer.customer_id == customer_id).first()

def get_customer_by_credentials(session: Session, full_name: str, phone_number: str):
    """
    Retrieve a customer by matching full_name and phone_number.
    Performs case-insensitive matching for full_name and strips whitespace from both.
    """
    if not full_name or not phone_number:
        return None
        
    cleaned_name = full_name.strip().lower()
    cleaned_phone = phone_number.strip()
    
    customers = session.query(Customer).filter(Customer.phone_number == cleaned_phone).all()
    for cust in customers:
        if cust.full_name.strip().lower() == cleaned_name:
            return cust
    return None
