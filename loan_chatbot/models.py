import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Customer(Base):
    __tablename__ = 'customers'

    customer_id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String, nullable=False)
    phone_number = Column(String)
    national_id = Column(String)
    city = Column(String)
    occupation = Column(String)
    preferred_language = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    loan = relationship("Loan", back_populates="customer", uselist=False, cascade="all, delete-orphan")
    hyperpersona = relationship("HyperPersona", back_populates="customer", uselist=False, cascade="all, delete-orphan")
    payment_personas = relationship("PaymentPersona", back_populates="customer", cascade="all, delete-orphan")
    conversations = relationship("Conversation", back_populates="customer", cascade="all, delete-orphan")
    commitments = relationship("PaymentCommitment", back_populates="customer", cascade="all, delete-orphan")


class Loan(Base):
    __tablename__ = 'loans'

    loan_id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('customers.customer_id', ondelete='CASCADE'), nullable=False)
    
    loan_type = Column(String)
    principal_amount = Column(Float)
    pending_amount = Column(Float)
    emi_amount = Column(Float)
    
    emi_paid_count = Column(Integer, default=0)
    emi_pending_count = Column(Integer, default=0)
    
    due_date = Column(Date)
    days_past_due = Column(Integer, default=0)
    
    credit_score = Column(Integer)
    risk_level = Column(String)
    call_priority = Column(String)
    
    payment_emi_missed_reason = Column(String)
    
    penalty_charges = Column(Float, default=0.0)
    interest_rate = Column(Float)
    loan_start_date = Column(Date)
    tenure_months = Column(Integer)
    
    account_status = Column(String)
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    customer = relationship("Customer", back_populates="loan")
    payment_personas = relationship("PaymentPersona", back_populates="loan", cascade="all, delete-orphan")
    conversations = relationship("Conversation", back_populates="loan")
    commitments = relationship("PaymentCommitment", back_populates="loan")


class HyperPersona(Base):
    __tablename__ = 'hyper_personas'

    hyperpersona_id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('customers.customer_id', ondelete='CASCADE'), nullable=False)
    
    persona_name = Column(String)
    
    # Custom high-fidelity columns matching custom personas table
    payment_persona = Column(String)
    human_persona = Column(String)
    interruption_count = Column(Integer, default=0)
    redirect_acceptance = Column(Float, default=1.0)
    communication_style = Column(String)
    
    listens_patiently = Column(Boolean, default=True)
    interrupts_often = Column(Boolean, default=False)
    
    patience_level = Column(Integer)
    resistance_level = Column(Float) # Converted from Integer to Float
    
    emotional_tone = Column(String)
    preferred_agent_style = Column(String)
    max_agent_sentences = Column(Integer, default=2)
    
    pause_frequency = Column(String)
    explanation_depth = Column(String)
    option_strategy = Column(String)
    interruption_handling = Column(String)
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    customer = relationship("Customer", back_populates="hyperpersona")
    conversations = relationship("Conversation", back_populates="hyperpersona")


class Conversation(Base):
    __tablename__ = 'conversations'

    conversation_id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('customers.customer_id', ondelete='CASCADE'), nullable=False)
    loan_id = Column(Integer, ForeignKey('loans.loan_id', ondelete='CASCADE'), nullable=False)
    hyperpersona_id = Column(Integer, ForeignKey('hyper_personas.hyperpersona_id', ondelete='CASCADE'), nullable=False)
    payment_persona_id = Column(Integer, ForeignKey('payment_personas.payment_persona_id', ondelete='SET NULL'), nullable=True)
    
    status = Column(String, default='IN_PROGRESS') # IN_PROGRESS, COMPLETED
    
    started_at = Column(DateTime, default=datetime.datetime.utcnow)
    ended_at = Column(DateTime)
    
    summary = Column(String)
    payment_intent = Column(String) # promised, refused, partial, escalate, unknown
    
    promised_payment_date = Column(Date)
    promised_amount = Column(Float)
    
    missed_emi_reason = Column(String)
    next_action = Column(String)
    
    current_stage = Column(String, default='STAGE 1 — GREETING')
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    customer = relationship("Customer", back_populates="conversations")
    loan = relationship("Loan", back_populates="conversations")
    hyperpersona = relationship("HyperPersona", back_populates="conversations")
    payment_persona = relationship("PaymentPersona", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")
    commitments = relationship("PaymentCommitment", back_populates="conversation", cascade="all, delete-orphan")


class Message(Base):
    __tablename__ = 'messages'

    message_id = Column(Integer, primary_key=True, autoincrement=True)
    conversation_id = Column(Integer, ForeignKey('conversations.conversation_id', ondelete='CASCADE'), nullable=False)
    
    sender = Column(String) # customer, agent (chatbot)
    message_text = Column(String, nullable=False)
    
    detected_intent = Column(String)
    sentiment = Column(String)
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    conversation = relationship("Conversation", back_populates="messages")


class PaymentCommitment(Base):
    __tablename__ = 'payment_commitments'

    commitment_id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('customers.customer_id', ondelete='CASCADE'), nullable=False)
    loan_id = Column(Integer, ForeignKey('loans.loan_id', ondelete='CASCADE'), nullable=False)
    conversation_id = Column(Integer, ForeignKey('conversations.conversation_id', ondelete='CASCADE'), nullable=False)
    
    promised_amount = Column(Float)
    promised_date = Column(Date)
    commitment_status = Column(String, default='ACTIVE') # ACTIVE, MET, BROKEN
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    customer = relationship("Customer", back_populates="commitments")
    loan = relationship("Loan", back_populates="commitments")
    conversation = relationship("Conversation", back_populates="commitments")


class PaymentPersona(Base):
    __tablename__ = 'payment_personas'

    payment_persona_id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('customers.customer_id', ondelete='CASCADE'), nullable=False)
    loan_id = Column(Integer, ForeignKey('loans.loan_id', ondelete='CASCADE'), nullable=False)
    
    persona_label = Column(String)
    ability_to_pay = Column(Float, default=0.5)
    current_income = Column(Float)
    income_growth_percent = Column(Float)
    current_loan_interest_rate = Column(Float)
    eligible_new_loan_interest_rate = Column(Float)
    refinance_eligible = Column(Boolean, default=False)
    estimated_monthly_saving = Column(Float)
    
    payment_barrier = Column(String)
    negotiation_style = Column(String)
    preferred_resolution = Column(String)
    recommended_agent_strategy = Column(String)
    agent_instruction = Column(String)
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # Relationships
    customer = relationship("Customer", back_populates="payment_personas")
    loan = relationship("Loan", back_populates="payment_personas")
    conversations = relationship("Conversation", back_populates="payment_persona")
