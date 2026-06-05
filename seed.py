import datetime
from database import engine, Base, session_factory
from models import Customer, Loan, HyperPersona, PaymentPersona

def seed_database():
    """Drops tables, recreates them, and seeds custom customer-loan-persona-payment_persona profiles."""
    print("Dropping existing tables...")
    Base.metadata.drop_all(bind=engine)
    
    print("Creating new tables...")
    Base.metadata.create_all(bind=engine)
    
    session = session_factory()
    
    print("Seeding custom customer, loan, persona, and payment persona data...")
    
    # IDENTICAL LOAN OBJECT for both Papince and Abhay
    # This represents the exact same financial delinquency context
    def create_identical_loan(cust_id):
        return Loan(
            customer_id=cust_id,
            loan_type="Personal Loan",
            principal_amount=300000.0,
            pending_amount=45000.0,
            emi_amount=7500.0,
            emi_paid_count=15,
            emi_pending_count=5,
            due_date=datetime.date(2026, 5, 15), # 19 Days past due relative to June 3, 2026
            days_past_due=19,
            credit_score=680,
            risk_level="Medium",
            call_priority="High",
            payment_emi_missed_reason="Not captured yet",
            penalty_charges=500.0,
            interest_rate=12.0,
            loan_start_date=datetime.date(2025, 2, 15),
            tenure_months=20,
            account_status="Overdue"
        )

    # 1. Custom Customer: Papince
    c1 = Customer(
        full_name="Papince",
        phone_number="7011019759",
        national_id="XXXX-XXXX-1111",
        city="Delhi",
        occupation="Business Owner",
        preferred_language="English"
    )
    session.add(c1)
    session.flush()
    
    l1 = create_identical_loan(c1.customer_id)
    session.add(l1)
    session.flush()
    
    hp1 = HyperPersona(
        customer_id=c1.customer_id,
        persona_name="Papince (Cooperative Negotiator)",
        payment_persona="PP-04 Negotiator",
        human_persona="HP-09 Cooperative Listener",
        interruption_count=0,
        redirect_acceptance=0.92,
        communication_style="Direct",
        listens_patiently=True,
        interrupts_often=False,
        patience_level=9,
        resistance_level=0.70,
        emotional_tone="Calm",
        preferred_agent_style="Empathetic Detailed",
        max_agent_sentences=3,
        pause_frequency="low",
        explanation_depth="detailed",
        option_strategy="multiple_options",
        interruption_handling="listen"
    )
    pp1 = PaymentPersona(
        customer_id=c1.customer_id,
        loan_id=l1.loan_id,
        persona_label="PP-04 Negotiator",
        ability_to_pay=0.75,
        current_income=150000.0,
        income_growth_percent=15.0,
        current_loan_interest_rate=12.0,
        eligible_new_loan_interest_rate=10.5,
        refinance_eligible=True,
        estimated_monthly_saving=1200.0,
        payment_barrier="working_capital_delay",
        negotiation_style="Collaborative",
        preferred_resolution="refinance",
        recommended_agent_strategy="Lower Rate Offer",
        agent_instruction="Offer a lower interest rate of 10.5% to save Rs. 1,200 per month."
    )
    session.add_all([hp1, pp1])

    # 2. Custom Customer: Abhay
    c2 = Customer(
        full_name="Abhay",
        phone_number="9876543211",
        national_id="XXXX-XXXX-2222",
        city="Mumbai",
        occupation="Software Consultant",
        preferred_language="English"
    )
    session.add(c2)
    session.flush()
    
    l2 = create_identical_loan(c2.customer_id)
    l2.interest_rate = 10.0  # Set current interest rate to 10%
    session.add(l2)
    session.flush()
    
    hp2 = HyperPersona(
        customer_id=c2.customer_id,
        persona_name="Abhay (Defensive Interrupter)",
        payment_persona="PP-04 Negotiator",
        human_persona="HP-10 Interruptive Listener",
        interruption_count=6,
        redirect_acceptance=0.90,
        communication_style="Interruptive",
        listens_patiently=False,
        interrupts_often=True,
        patience_level=3,
        resistance_level=0.70,
        emotional_tone="Calm",
        preferred_agent_style="Concise Direct",
        max_agent_sentences=1,
        pause_frequency="high",
        explanation_depth="brief",
        option_strategy="one_option",
        interruption_handling="yield"
    )
    pp2 = PaymentPersona(
        customer_id=c2.customer_id,
        loan_id=l2.loan_id,
        persona_label="PP-04 Negotiator",
        ability_to_pay=0.90,
        current_income=200000.0,
        income_growth_percent=25.0,
        current_loan_interest_rate=10.0,
        eligible_new_loan_interest_rate=12.5,
        refinance_eligible=False,
        estimated_monthly_saving=0.0,
        payment_barrier="salary_delay",
        negotiation_style="Factual",
        preferred_resolution="partial_payment",
        recommended_agent_strategy="Part-wise Split Payment Offer",
        agent_instruction="Do NOT offer refinance. Instead, offer to break down the overdue EMI of Rs. 7,500 into three small weekly payments of Rs. 2,500 each to accommodate his cash flow constraints."
    )
    session.add_all([hp2, pp2])

    # 3. Customer 3: Sunita Reddy (Stressed Customer)
    c3 = Customer(
        full_name="Sunita Reddy",
        phone_number="9876543212",
        national_id="XXXX-XXXX-3333",
        city="Hyderabad",
        occupation="School Teacher",
        preferred_language="Telugu"
    )
    session.add(c3)
    session.flush()
    
    l3 = Loan(
        customer_id=c3.customer_id,
        loan_type="Two-Wheeler Loan",
        principal_amount=120000.0,
        pending_amount=35000.0,
        emi_amount=3500.0,
        emi_paid_count=24,
        emi_pending_count=10,
        due_date=datetime.date(2026, 4, 30),
        days_past_due=34,
        credit_score=620,
        risk_level="High",
        call_priority="High",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=500.0,
        interest_rate=12.0,
        loan_start_date=datetime.date(2023, 10, 1),
        tenure_months=34,
        account_status="Overdue"
    )
    session.add(l3)
    session.flush()
    
    hp3 = HyperPersona(
        customer_id=c3.customer_id,
        persona_name="Stressed Customer",
        payment_persona="PP-02 Compliant",
        human_persona="HP-03 Supportive Anxious",
        interruption_count=1,
        redirect_acceptance=0.85,
        communication_style="Supportive",
        listens_patiently=True,
        interrupts_often=False,
        patience_level=4,
        resistance_level=0.50,
        emotional_tone="Anxious",
        preferred_agent_style="Supportive",
        max_agent_sentences=2,
        pause_frequency="medium",
        explanation_depth="detailed",
        option_strategy="multiple_options",
        interruption_handling="reassure"
    )
    pp3 = PaymentPersona(
        customer_id=c3.customer_id,
        loan_id=l3.loan_id,
        persona_label="PP-02 Compliant",
        ability_to_pay=0.40,
        current_income=45000.0,
        income_growth_percent=3.0,
        current_loan_interest_rate=12.0,
        eligible_new_loan_interest_rate=12.0,
        refinance_eligible=False,
        estimated_monthly_saving=0.0,
        payment_barrier="medical_emergency",
        negotiation_style="Apologetic",
        preferred_resolution="restructure",
        recommended_agent_strategy="Empathetic Restructuring",
        agent_instruction="Acknowledge medical hardship, offer 2-month EMI holiday or tenure extension to lower monthly EMIs."
    )
    session.add_all([hp3, pp3])

    # 4. Customer 4: Amit Patel (Angry Customer)
    c4 = Customer(
        full_name="Amit Patel",
        phone_number="9876543213",
        national_id="XXXX-XXXX-4444",
        city="Ahmedabad",
        occupation="Retail Distributor",
        preferred_language="Gujarati"
    )
    session.add(c4)
    session.flush()
    
    l4 = Loan(
        customer_id=c4.customer_id,
        loan_type="Business Loan",
        principal_amount=1500000.0,
        pending_amount=600000.0,
        emi_amount=50000.0,
        emi_paid_count=24,
        emi_pending_count=12,
        due_date=datetime.date(2026, 5, 5),
        days_past_due=29,
        credit_score=580,
        risk_level="High",
        call_priority="Critical",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=4500.0,
        interest_rate=16.0,
        loan_start_date=datetime.date(2023, 5, 10),
        tenure_months=36,
        account_status="Overdue"
    )
    session.add(l4)
    session.flush()
    
    hp4 = HyperPersona(
        customer_id=c4.customer_id,
        persona_name="Angry Customer",
        payment_persona="PP-05 Hostile",
        human_persona="HP-05 Resentful",
        interruption_count=5,
        redirect_acceptance=0.15,
        communication_style="Combative",
        listens_patiently=False,
        interrupts_often=True,
        patience_level=1,
        resistance_level=0.85,
        emotional_tone="Hostile",
        preferred_agent_style="Empathetic",
        max_agent_sentences=2,
        pause_frequency="medium",
        explanation_depth="brief",
        option_strategy="one_option",
        interruption_handling="de-escalate"
    )
    pp4 = PaymentPersona(
        customer_id=c4.customer_id,
        loan_id=l4.loan_id,
        persona_label="PP-05 Hostile",
        ability_to_pay=0.60,
        current_income=120000.0,
        income_growth_percent=5.0,
        current_loan_interest_rate=16.0,
        eligible_new_loan_interest_rate=13.5,
        refinance_eligible=True,
        estimated_monthly_saving=4000.0,
        payment_barrier="business_loss",
        negotiation_style="Defensive",
        preferred_resolution="refinance",
        recommended_agent_strategy="Substantial Savings Presentation",
        agent_instruction="De-escalate carefully, then offer a major refinance rate drop to 13.5% that saves him Rs. 4,000 per month."
    )
    session.add_all([hp4, pp4])

    # 5. Customer 5: Vikram Singh (Resistant Customer)
    c5 = Customer(
        full_name="Vikram Singh",
        phone_number="9876543214",
        national_id="XXXX-XXXX-5555",
        city="Jaipur",
        occupation="Contractor",
        preferred_language="Hindi"
    )
    session.add(c5)
    session.flush()
    
    l5 = Loan(
        customer_id=c5.customer_id,
        loan_type="Home Improvement Loan",
        principal_amount=500000.0,
        pending_amount=180000.0,
        emi_amount=15000.0,
        emi_paid_count=36,
        emi_pending_count=12,
        due_date=datetime.date(2026, 5, 15),
        days_past_due=19,
        credit_score=710,
        risk_level="Medium",
        call_priority="Medium",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=1200.0,
        interest_rate=10.5,
        loan_start_date=datetime.date(2022, 5, 20),
        tenure_months=48,
        account_status="Overdue"
    )
    session.add(l5)
    session.flush()
    
    hp5 = HyperPersona(
        customer_id=c5.customer_id,
        persona_name="Resistant Customer",
        payment_persona="PP-03 Resistant",
        human_persona="HP-04 Cold Factual",
        interruption_count=2,
        redirect_acceptance=0.45,
        communication_style="Direct",
        listens_patiently=True,
        interrupts_often=False,
        patience_level=6,
        resistance_level=0.90,
        emotional_tone="Cold",
        preferred_agent_style="Direct",
        max_agent_sentences=2,
        pause_frequency="low",
        explanation_depth="brief",
        option_strategy="one_option",
        interruption_handling="firm"
    )
    pp5 = PaymentPersona(
        customer_id=c5.customer_id,
        loan_id=l5.loan_id,
        persona_label="PP-03 Resistant",
        ability_to_pay=0.80,
        current_income=140000.0,
        income_growth_percent=8.0,
        current_loan_interest_rate=10.5,
        eligible_new_loan_interest_rate=9.5,
        refinance_eligible=True,
        estimated_monthly_saving=1500.0,
        payment_barrier="disputed_dues",
        negotiation_style="Firm",
        preferred_resolution="extension",
        recommended_agent_strategy="Fee Waiver & Direct Settlement",
        agent_instruction="Waive penalty fees, confirm outstanding Rs. 15,000 EMI payment and request immediate online transfer."
    )
    session.add_all([hp5, pp5])

    # 6. Customer 6: Kavitha Nair (Confused Customer)
    c6 = Customer(
        full_name="Kavitha Nair",
        phone_number="9876543215",
        national_id="XXXX-XXXX-6666",
        city="Kochi",
        occupation="Homemaker",
        preferred_language="Malayalam"
    )
    session.add(c6)
    session.flush()
    
    l6 = Loan(
        customer_id=c6.customer_id,
        loan_type="Gold Loan",
        principal_amount=180000.0,
        pending_amount=55000.0,
        emi_amount=6000.0,
        emi_paid_count=20,
        emi_pending_count=10,
        due_date=datetime.date(2026, 5, 28),
        days_past_due=6,
        credit_score=680,
        risk_level="Low",
        call_priority="Low",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=250.0,
        interest_rate=9.5,
        loan_start_date=datetime.date(2024, 1, 15),
        tenure_months=30,
        account_status="Overdue"
    )
    session.add(l6)
    session.flush()
    
    hp6 = HyperPersona(
        customer_id=c6.customer_id,
        persona_name="Confused Customer",
        payment_persona="PP-06 Uncertain",
        human_persona="HP-06 Simple Inquirer",
        interruption_count=1,
        redirect_acceptance=0.75,
        communication_style="Simple",
        listens_patiently=True,
        interrupts_often=False,
        patience_level=7,
        resistance_level=0.40,
        emotional_tone="Uncertain",
        preferred_agent_style="Simple",
        max_agent_sentences=2,
        pause_frequency="high",
        explanation_depth="detailed",
        option_strategy="one_option",
        interruption_handling="explain"
    )
    pp6 = PaymentPersona(
        customer_id=c6.customer_id,
        loan_id=l6.loan_id,
        persona_label="PP-06 Uncertain",
        ability_to_pay=0.50,
        current_income=30000.0,
        income_growth_percent=0.0,
        current_loan_interest_rate=9.5,
        eligible_new_loan_interest_rate=9.5,
        refinance_eligible=False,
        estimated_monthly_saving=0.0,
        payment_barrier="forgetfulness",
        negotiation_style="Inquisitive",
        preferred_resolution="extension",
        recommended_agent_strategy="Simple Instruction Walkthrough",
        agent_instruction="Explain dates with simple language. Offer 3 days interest-free grace period with clear SMS payment link."
    )
    session.add_all([hp6, pp6])

    # 7. Customer 7: Deepak Verma (Cooperative Customer)
    c7 = Customer(
        full_name="Deepak Verma",
        phone_number="9876543216",
        national_id="XXXX-XXXX-7777",
        city="Bangalore",
        occupation="Software Engineer",
        preferred_language="English"
    )
    session.add(c7)
    session.flush()
    
    l7 = Loan(
        customer_id=c7.customer_id,
        loan_type="Car Loan",
        principal_amount=800000.0,
        pending_amount=120000.0,
        emi_amount=16500.0,
        emi_paid_count=54,
        emi_pending_count=6,
        due_date=datetime.date(2026, 5, 30),
        days_past_due=4,
        credit_score=760,
        risk_level="Low",
        call_priority="Low",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=0.0,
        interest_rate=8.5,
        loan_start_date=datetime.date(2021, 6, 5),
        tenure_months=60,
        account_status="Overdue"
    )
    session.add(l7)
    session.flush()
    
    hp7 = HyperPersona(
        customer_id=c7.customer_id,
        persona_name="Cooperative Customer",
        payment_persona="PP-01 Proactive",
        human_persona="HP-01 Cooperative",
        interruption_count=0,
        redirect_acceptance=0.98,
        communication_style="Friendly",
        listens_patiently=True,
        interrupts_often=False,
        patience_level=9,
        resistance_level=0.10,
        emotional_tone="Polite",
        preferred_agent_style="Friendly",
        max_agent_sentences=3,
        pause_frequency="low",
        explanation_depth="detailed",
        option_strategy="multiple_options",
        interruption_handling="listen"
    )
    pp7 = PaymentPersona(
        customer_id=c7.customer_id,
        loan_id=l7.loan_id,
        persona_label="PP-01 Proactive",
        ability_to_pay=0.95,
        current_income=180000.0,
        income_growth_percent=18.0,
        current_loan_interest_rate=8.5,
        eligible_new_loan_interest_rate=7.5,
        refinance_eligible=True,
        estimated_monthly_saving=1800.0,
        payment_barrier="forgetfulness",
        negotiation_style="Polite",
        preferred_resolution="refinance",
        recommended_agent_strategy="Pre-approved Premium Refinance",
        agent_instruction="Praise his great credit score of 760 and offer an exclusive pre-approved refinance rate of 7.5% saving Rs. 1,800/month."
    )
    session.add_all([hp7, pp7])

    # 8. Customer 8: Sanjay Gupta (Financially Distressed Customer)
    c8 = Customer(
        full_name="Sanjay Gupta",
        phone_number="9876543217",
        national_id="XXXX-XXXX-8888",
        city="Kolkata",
        occupation="Taxi Driver",
        preferred_language="Bengali"
    )
    session.add(c8)
    session.flush()
    
    l8 = Loan(
        customer_id=c8.customer_id,
        loan_type="Microfinance Loan",
        principal_amount=50000.0,
        pending_amount=15000.0,
        emi_amount=2500.0,
        emi_paid_count=14,
        emi_pending_count=6,
        due_date=datetime.date(2026, 4, 15),
        days_past_due=49,
        credit_score=530,
        risk_level="High",
        call_priority="Critical",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=800.0,
        interest_rate=18.0,
        loan_start_date=datetime.date(2024, 10, 10),
        tenure_months=20,
        account_status="Overdue"
    )
    session.add(l8)
    session.flush()
    
    hp8 = HyperPersona(
        customer_id=c8.customer_id,
        persona_name="Financially Distressed Customer",
        payment_persona="PP-07 Helpless",
        human_persona="HP-07 Depressed",
        interruption_count=1,
        redirect_acceptance=0.60,
        communication_style="Soft-spoken",
        listens_patiently=True,
        interrupts_often=False,
        patience_level=5,
        resistance_level=0.70,
        emotional_tone="Depressed",
        preferred_agent_style="Flexible",
        max_agent_sentences=2,
        pause_frequency="medium",
        explanation_depth="detailed",
        option_strategy="multiple_options",
        interruption_handling="empathy"
    )
    pp8 = PaymentPersona(
        customer_id=c8.customer_id,
        loan_id=l8.loan_id,
        persona_label="PP-07 Helpless",
        ability_to_pay=0.20,
        current_income=20000.0,
        income_growth_percent=-10.0,
        current_loan_interest_rate=18.0,
        eligible_new_loan_interest_rate=18.0,
        refinance_eligible=False,
        estimated_monthly_saving=0.0,
        payment_barrier="income_loss",
        negotiation_style="Passive",
        preferred_resolution="restructure",
        recommended_agent_strategy="Extreme Hardship Plan",
        agent_instruction="Do not pressure for full EMI. Offer a tiny partial payment of Rs. 1,000 today and extend tenure by 3 months."
    )
    session.add_all([hp8, pp8])

    # 9. Customer 9: Meera Iyer (Busy Professional)
    c9 = Customer(
        full_name="Meera Iyer",
        phone_number="9876543218",
        national_id="XXXX-XXXX-9999",
        city="Chennai",
        occupation="Corporate Lawyer",
        preferred_language="English"
    )
    session.add(c9)
    session.flush()
    
    l9 = Loan(
        customer_id=c9.customer_id,
        loan_type="Personal Loan",
        principal_amount=600000.0,
        pending_amount=150000.0,
        emi_amount=20000.0,
        emi_paid_count=24,
        emi_pending_count=6,
        due_date=datetime.date(2026, 5, 29),
        days_past_due=5,
        credit_score=740,
        risk_level="Low",
        call_priority="Low",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=500.0,
        interest_rate=12.5,
        loan_start_date=datetime.date(2024, 1, 10),
        tenure_months=30,
        account_status="Overdue"
    )
    session.add(l9)
    session.flush()
    
    hp9 = HyperPersona(
        customer_id=c9.customer_id,
        persona_name="Busy Professional",
        payment_persona="PP-08 Hurried",
        human_persona="HP-08 Direct Factual",
        interruption_count=4,
        redirect_acceptance=0.50,
        communication_style="Direct",
        listens_patiently=False,
        interrupts_often=True,
        patience_level=3,
        resistance_level=0.50,
        emotional_tone="Hurried",
        preferred_agent_style="Fast-paced",
        max_agent_sentences=1,
        pause_frequency="low",
        explanation_depth="brief",
        option_strategy="one_option",
        interruption_handling="yield"
    )
    pp9 = PaymentPersona(
        customer_id=c9.customer_id,
        loan_id=l9.loan_id,
        persona_label="PP-08 Hurried",
        ability_to_pay=0.90,
        current_income=250000.0,
        income_growth_percent=15.0,
        current_loan_interest_rate=12.5,
        eligible_new_loan_interest_rate=11.0,
        refinance_eligible=True,
        estimated_monthly_saving=2200.0,
        payment_barrier="schedule_clash",
        negotiation_style="Direct",
        preferred_resolution="refinance",
        recommended_agent_strategy="Rapid Premium Refinance Offer",
        agent_instruction="Negotiate in exactly one sentence. Offer quick refinance to 11.0% saving Rs. 2,200/month via WhatsApp link."
    )
    session.add_all([hp9, pp9])

    # 10. Customer 10: Rohan Deshmukh (Skeptical Customer)
    c10 = Customer(
        full_name="Rohan Deshmukh",
        phone_number="9876543219",
        national_id="XXXX-XXXX-0000",
        city="Pune",
        occupation="Retired Bank Clerk",
        preferred_language="Marathi"
    )
    session.add(c10)
    session.flush()
    
    l10 = Loan(
        customer_id=c10.customer_id,
        loan_type="Home Loan",
        principal_amount=3500000.0,
        pending_amount=1200000.0,
        emi_amount=32000.0,
        emi_paid_count=120,
        emi_pending_count=60,
        due_date=datetime.date(2026, 5, 12),
        days_past_due=22,
        credit_score=720,
        risk_level="Medium",
        call_priority="Medium",
        payment_emi_missed_reason="Not captured yet",
        penalty_charges=1500.0,
        interest_rate=9.0,
        loan_start_date=datetime.date(2016, 5, 15),
        tenure_months=180,
        account_status="Overdue"
    )
    session.add(l10)
    session.flush()
    
    hp10 = HyperPersona(
        customer_id=c10.customer_id,
        persona_name="Skeptical Customer",
        payment_persona="PP-09 Inquisitive",
        human_persona="HP-09 Questioning",
        interruption_count=3,
        redirect_acceptance=0.35,
        communication_style="Formal",
        listens_patiently=True,
        interrupts_often=True,
        patience_level=5,
        resistance_level=0.70,
        emotional_tone="Suspicious",
        preferred_agent_style="Formal",
        max_agent_sentences=2,
        pause_frequency="medium",
        explanation_depth="detailed",
        option_strategy="one_option",
        interruption_handling="verify"
    )
    pp10 = PaymentPersona(
        customer_id=c10.customer_id,
        loan_id=l10.loan_id,
        persona_label="PP-09 Inquisitive",
        ability_to_pay=0.70,
        current_income=60000.0,
        income_growth_percent=0.0,
        current_loan_interest_rate=9.0,
        eligible_new_loan_interest_rate=8.0,
        refinance_eligible=True,
        estimated_monthly_saving=3200.0,
        payment_barrier="interest_dispute",
        negotiation_style="Formal",
        preferred_resolution="refinance",
        recommended_agent_strategy="Analytical Savings Pitch",
        agent_instruction="Use precise, formal math to show a refinance to 8.0% saves exactly Rs. 3,200/month over remaining 60 months."
    )
    session.add_all([hp10, pp10])

    session.commit()
    session.close()
    print("Database seeding completed successfully! Seeded 10 detailed behavioral and payment personas.")

if __name__ == "__main__":
    seed_database()
