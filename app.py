import os
import datetime
import streamlit as st
from dotenv import load_dotenv

# Import database and repository layers
from database import session_factory, engine, Base
import models
# Ensure all tables are created (including payment_personas)
Base.metadata.create_all(bind=engine)

from repositories import customer_repo, loan_repo, persona_repo, conversation_repo, payment_persona_repo
from services import chat_service, intent_detector, sentiment_detector, summary_generator, conversation_planner

# Load environment variables
load_dotenv()

# Set up page configurations
st.set_page_config(
    page_title="FinGuard AI | Hyper-Persona Repayment Portal",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-End Premium CSS styling
st.markdown("""
<style>
    /* Main App Layout Styles */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Outfit', sans-serif;
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    
    /* Header & Titles */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
        color: #ffffff;
    }
    
    /* Premium Glassmorphic Cards */
    .glass-card {
        background: rgba(17, 24, 39, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(12px);
    }
    
    .loan-metric-box {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 12px 16px;
        text-align: center;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .loan-metric-box:hover {
        transform: translateY(-2px);
        border-color: rgba(0, 242, 254, 0.3);
    }
    
    .loan-metric-val {
        font-size: 20px;
        font-weight: 700;
        color: #00f2fe;
    }
    .loan-metric-lbl {
        font-size: 11px;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 4px;
    }
    
    /* Chat Bubble System */
    .chat-bubble-agent {
        background: linear-gradient(135deg, #1e1b4b 0%, #1e1e38 100%);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 16px 16px 16px 0px;
        padding: 16px;
        margin-bottom: 12px;
        max-width: 85%;
        color: #f1f5f9;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
    }
    
    .chat-bubble-customer {
        background: linear-gradient(135deg, #0d5c75 0%, #0f3d4c 100%);
        border: 1px solid rgba(0, 242, 254, 0.2);
        border-radius: 16px 16px 0px 16px;
        padding: 16px;
        margin-bottom: 12px;
        margin-left: auto;
        max-width: 85%;
        color: #ffffff;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
    }
    
    .chat-label-agent {
        font-size: 11px;
        font-weight: 600;
        color: #818cf8;
        margin-bottom: 4px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .chat-label-customer {
        font-size: 11px;
        font-weight: 600;
        color: #38bdf8;
        margin-bottom: 4px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        text-align: right;
    }
    
    /* Interactive Badges */
    .badge-intent {
        background-color: #0369a1;
        color: #e0f2fe;
        font-size: 11px;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 9999px;
        display: inline-block;
        margin-top: 6px;
    }
    .badge-sentiment {
        background-color: #0f766e;
        color: #ccfbf1;
        font-size: 11px;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 9999px;
        display: inline-block;
        margin-top: 6px;
        margin-left: 6px;
    }
</style>
""", unsafe_allow_html=True)


# Initialize Session States
if "logged_in_customer_id" not in st.session_state:
    st.session_state.logged_in_customer_id = None
if "active_conversation_id" not in st.session_state:
    st.session_state.active_conversation_id = None
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []
if "conversation_started" not in st.session_state:
    st.session_state.conversation_started = False
if "conversation_ended" not in st.session_state:
    st.session_state.conversation_ended = False
if "summary_data" not in st.session_state:
    st.session_state.summary_data = None
if "persona_evolution" not in st.session_state:
    st.session_state.persona_evolution = None
if "sidebar_groq_key" not in st.session_state:
    st.session_state.sidebar_groq_key = None
if "sidebar_openai_key" not in st.session_state:
    st.session_state.sidebar_openai_key = None
if "planner_report" not in st.session_state:
    st.session_state.planner_report = None

# Render Sidebar for Cognitive AI Settings
with st.sidebar:
    st.markdown("<h2 style='color:#00f2fe;'>🧠 Cognitive AI Settings</h2>", unsafe_allow_html=True)
    st.write("Provide an API Key below if it is not configured in the `.env` file.")
    
    # Load from env to show status
    env_groq = os.getenv("GROQ_API_KEY")
    env_openai = os.getenv("OPENAI_API_KEY")
    
    # Groq Key
    if env_groq:
        st.success("✅ Groq Key loaded from env")
        st.session_state.sidebar_groq_key = env_groq
    else:
        sidebar_groq = st.text_input("Groq API Key", type="password", key="sidebar_groq_key_input", placeholder="gsk_...")
        if sidebar_groq:
            st.session_state.sidebar_groq_key = sidebar_groq
            
    # OpenAI Key
    if env_openai:
        st.success("✅ OpenAI Key loaded from env")
        st.session_state.sidebar_openai_key = env_openai
    else:
        sidebar_openai = st.text_input("OpenAI API Key", type="password", key="sidebar_openai_key_input", placeholder="sk-...")
        if sidebar_openai:
            st.session_state.sidebar_openai_key = sidebar_openai
            
    st.markdown("<hr style='opacity: 0.15;' />", unsafe_allow_html=True)
    st.markdown("### 🎯 Recovery Stages & Pipeline")
    st.write("This chatbot is 100% LLM prompt-driven. Make sure to supply an API Key to begin.")
    
    st.markdown("<hr style='opacity: 0.15;' />", unsafe_allow_html=True)
    st.markdown("### 🛠️ Database Management")
    if st.button("🔄 Reset & Seed Database", help="Click to drop, recreate, and seed the database with the 10 custom borrower profiles."):
        try:
            from seed import seed_database
            seed_database()
            st.success("✅ Database seeded! Re-log in to view.")
            st.session_state.logged_in_customer_id = None
            st.session_state.conversation_started = False
            st.session_state.chat_messages = []
            st.rerun()
        except Exception as err:
            st.error(f"❌ Seeding error: {err}")


# Helper DB operations wrapper
def get_db_data():
    session = session_factory()
    try:
        customers = customer_repo.get_all_customers(session)
        # Fetch detailed mapped models for the logged in customer if any
        customer = None
        loan = None
        persona = None
        payment_persona = None
        
        if st.session_state.logged_in_customer_id:
            customer = customer_repo.get_customer_by_id(session, st.session_state.logged_in_customer_id)
            if customer:
                loan = loan_repo.get_loan_by_customer_id(session, customer.customer_id)
                persona = persona_repo.get_persona_by_customer_id(session, customer.customer_id)
                if loan:
                    payment_persona = payment_persona_repo.get_payment_persona_by_customer_and_loan(session, customer.customer_id, loan.loan_id)
                
        return customers, customer, loan, persona, payment_persona
    finally:
        session.close()


customers_list, logged_customer, active_loan, active_persona, active_payment_persona = get_db_data()


# -----------------------------------------------------------------------------
# VIEW 1: Login View
# -----------------------------------------------------------------------------
if not st.session_state.logged_in_customer_id:
    # Top banner styling
    st.markdown("<h1 style='text-align: center; margin-top: 40px; color: #00f2fe;'>🏦 FinGuard Repayment Intelligence</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 16px; color: #94a3b8; margin-bottom: 40px;'>Empathetic Collection Assistance Powered by Hyper-Persona Mapping</p>", unsafe_allow_html=True)
    
    # Outer columns to center the Login screen
    col1, col2, col3 = st.columns([1.5, 2, 1.5])
    
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("🔑 Secure Customer Log In")
        st.write("Please enter your registered credentials to access your active repayment plan.")
        
        # User input fields
        login_name = st.text_input("Full Name", placeholder="e.g. Papince")
        login_phone = st.text_input("Phone Number", placeholder="e.g. 7011019759")
        
        login_btn = st.button("Verify Profile & Log In", use_container_width=True)
        
        if login_btn:
            if not login_name or not login_phone:
                st.error("⚠️ Please enter both your Full Name and Phone Number.")
            else:
                # Query database
                session = session_factory()
                try:
                    matched_customer = customer_repo.get_customer_by_credentials(session, login_name, login_phone)
                    if matched_customer:
                        st.session_state.logged_in_customer_id = matched_customer.customer_id
                        st.success(f"✔️ Welcome back, {matched_customer.full_name}! Logging in...")
                        st.rerun()
                    else:
                        st.error("❌ Authentication Failed: Name or Phone Number does not match our records.")
                finally:
                    session.close()
        st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # DEMO DRAWER: Interactive seeder credentials helper
    # -------------------------------------------------------------------------
    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.expander("💡 Demo Credentials & Persona Index (For Testing Purposes)", expanded=False):
        st.write("You can copy-paste any of the seeded Indian profiles below into the fields above, or use the **Quick Demo Login** button next to them to log in instantly!")
        
        if not customers_list:
            st.warning("⚠️ The database appears to be empty. Please run `python seed.py` to populate customer records.")
        else:
            # Build clean table with instant login buttons
            session = session_factory()
            try:
                for idx, c in enumerate(customers_list, 1):
                    # Fetch their persona
                    p = persona_repo.get_persona_by_customer_id(session, c.customer_id)
                    l = loan_repo.get_loan_by_customer_id(session, c.customer_id)
                    
                    p_name = p.persona_name if p else "Standard"
                    emi_val = f"Rs. {int(l.emi_amount)}" if l else "N/A"
                    dpd_val = f"{l.days_past_due} Days" if l else "N/A"
                    
                    demo_col1, demo_col2, demo_col3, demo_col4, demo_col5, demo_col6 = st.columns([1.5, 1.2, 1, 1.5, 0.8, 1])
                    
                    with demo_col1:
                        st.write(f"**{idx}. {c.full_name}**")
                    with demo_col2:
                        st.code(c.phone_number)
                    with demo_col3:
                        st.write(c.city)
                    with demo_col4:
                        st.write(f"🎭 *{p_name}*")
                    with demo_col5:
                        st.write(f"🚨 {dpd_val}")
                    with demo_col6:
                        # Direct state login bypass button
                        if st.button(f"Quick Login", key=f"quick_login_{c.customer_id}"):
                            st.session_state.logged_in_customer_id = c.customer_id
                            st.rerun()
                    st.markdown("<hr style='margin: 4px 0; opacity: 0.15;' />", unsafe_allow_html=True)
            finally:
                session.close()

# -----------------------------------------------------------------------------
# VIEW 2: Logged In Chat Dashboard
# -----------------------------------------------------------------------------
else:
    # 1. Top Header Bar
    top_col1, top_col2 = st.columns([8, 2])
    with top_col1:
        st.markdown(f"""
        <div style='background: rgba(255,255,255,0.02); padding: 12px 20px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.05); margin-bottom: 24px; display: flex; justify-content: space-between; align-items: center;'>
            <span style='font-size: 22px; font-weight: 700; color: #ffffff;'>🏦 FinGuard Repayment Hub</span>
            <span style='font-size: 14px; color: #94a3b8;'>👤 Logged in as: <strong style='color:#00f2fe;'>{logged_customer.full_name}</strong> | 📱 {logged_customer.phone_number} | 📍 {logged_customer.city}</span>
        </div>
        """, unsafe_allow_html=True)
        
    with top_col2:
        logout_btn = st.button("🚪 Logout Profile", use_container_width=True)
        if logout_btn:
            # Clear all session states
            st.session_state.logged_in_customer_id = None
            st.session_state.active_conversation_id = None
            st.session_state.chat_messages = []
            st.session_state.conversation_started = False
            st.session_state.conversation_ended = False
            st.session_state.summary_data = None
            st.session_state.persona_evolution = None
            st.session_state.planner_report = None
            st.rerun()
            
    # Divide workspace into panels
    dash_col1, dash_col2 = st.columns([4, 6])
    
    # -------------------------------------------------------------------------
    # LEFT PANEL: Customer Details, Loan Metrics, Persona Card
    # -------------------------------------------------------------------------
    with dash_col1:
        # Customer Profile
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("<h3 style='margin-top:0; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom:8px; color: #00f2fe;'>👤 Borrower Profile</h3>", unsafe_allow_html=True)
        prof_col1, prof_col2 = st.columns(2)
        with prof_col1:
            st.write(f"**Occupation:** {logged_customer.occupation}")
            st.write(f"**Preferred Language:** {logged_customer.preferred_language}")
        with prof_col2:
            st.write(f"**National ID:** {logged_customer.national_id}")
            st.write(f"**City:** {logged_customer.city}")
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Loan status details
        if active_loan:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h3 style='margin-top:0; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom:8px; color: #00f2fe;'>💳 Loan Metrics</h3>", unsafe_allow_html=True)
            
            # Grid layout for metrics
            met_col1, met_col2, met_col3 = st.columns(3)
            with met_col1:
                st.markdown(f"<div class='loan-metric-box'><div class='loan-metric-val'>{active_loan.loan_type}</div><div class='loan-metric-lbl'>Loan Type</div></div>", unsafe_allow_html=True)
                st.markdown(f"<div class='loan-metric-box' style='margin-top:12px;'><div class='loan-metric-val'>Rs. {int(active_loan.emi_amount)}</div><div class='loan-metric-lbl'>Monthly EMI</div></div>", unsafe_allow_html=True)
                st.markdown(f"<div class='loan-metric-box' style='margin-top:12px;'><div class='loan-metric-val'>{active_loan.credit_score}</div><div class='loan-metric-lbl'>Credit Score</div></div>", unsafe_allow_html=True)
            with met_col2:
                st.markdown(f"<div class='loan-metric-box'><div class='loan-metric-val'>Rs. {int(active_loan.principal_amount)}</div><div class='loan-metric-lbl'>Principal</div></div>", unsafe_allow_html=True)
                st.markdown(f"<div class='loan-metric-box' style='margin-top:12px;'><div class='loan-metric-val'>{active_loan.emi_paid_count} / {active_loan.tenure_months}</div><div class='loan-metric-lbl'>Paid EMIs</div></div>", unsafe_allow_html=True)
                
                # Style risk badge
                risk_color = "#f43f5e" if active_loan.risk_level == "High" else ("#f59e0b" if active_loan.risk_level == "Medium" else "#10b981")
                st.markdown(f"<div class='loan-metric-box' style='margin-top:12px;'><div class='loan-metric-val' style='color:{risk_color};'>{active_loan.risk_level}</div><div class='loan-metric-lbl'>Risk Level</div></div>", unsafe_allow_html=True)
            with met_col3:
                st.markdown(f"<div class='loan-metric-box'><div class='loan-metric-val' style='color:#f43f5e;'>Rs. {int(active_loan.pending_amount)}</div><div class='loan-metric-lbl'>Pending Bal</div></div>", unsafe_allow_html=True)
                st.markdown(f"<div class='loan-metric-box' style='margin-top:12px;'><div class='loan-metric-val' style='color:#f43f5e;'>{active_loan.days_past_due} Days</div><div class='loan-metric-lbl'>Days Past Due</div></div>", unsafe_allow_html=True)
                
                # Style call priority
                prio_color = "#f43f5e" if active_loan.call_priority in ["Critical", "High"] else "#38bdf8"
                st.markdown(f"<div class='loan-metric-box' style='margin-top:12px;'><div class='loan-metric-val' style='color:{prio_color};'>{active_loan.call_priority}</div><div class='loan-metric-lbl'>Call Priority</div></div>", unsafe_allow_html=True)
                
            st.markdown("<br>", unsafe_allow_html=True)
            # Row 2 metrics
            sub_col1, sub_col2 = st.columns(2)
            with sub_col1:
                st.write(f"📅 **Due Date:** {active_loan.due_date}")
                st.write(f"📅 **Start Date:** {active_loan.loan_start_date}")
                st.write(f"📊 **Interest Rate:** {active_loan.interest_rate}%")
            with sub_col2:
                st.write(f"⚠️ **Penalty Charges:** Rs. {active_loan.penalty_charges}")
                st.write(f"🏷️ **Account Status:** `{active_loan.account_status}`")
                st.write(f"💬 **Missed Reason:** *{active_loan.payment_emi_missed_reason}*")
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.warning("⚠️ No loan record found for this customer.")
            
        # Persona traits
        if active_persona:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h3 style='margin-top:0; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom:8px; color: #00f2fe;'>🎭 Hyper-Persona Config</h3>", unsafe_allow_html=True)
            st.write(f"📌 **Persona Category:** `{active_persona.persona_name}`")
            
            # Patience and resistance metrics
            p_level = active_persona.patience_level if active_persona.patience_level is not None else 5
            r_level = active_persona.resistance_level if active_persona.resistance_level is not None else 0.5
            
            # Convert resistance level to progress bar value (0.0 to 1.0)
            r_progress = r_level if r_level <= 1.0 else r_level / 10.0
            r_display = f"{int(r_level * 100)}%" if r_level <= 1.0 else f"{r_level}/10"
            
            st.write(f"⏳ **Patience Level:** ({p_level}/10)")
            st.progress(p_level / 10.0)
            
            st.write(f"🛡️ **Resistance Level:** ({r_display})")
            st.progress(r_progress)
            
            st.markdown("<hr style='margin: 12px 0; opacity: 0.15;' />", unsafe_allow_html=True)
            
            # Primary attributes grid
            st.markdown("##### 📊 Behavioral Matrix")
            pers_col1, pers_col2 = st.columns(2)
            with pers_col1:
                st.write(f"💳 **Payment Persona:** `{active_persona.payment_persona or 'N/A'}`")
                st.write(f"👥 **Human Persona:** `{active_persona.human_persona or 'N/A'}`")
                st.write(f"🗣️ **Emotional Tone:** `{active_persona.emotional_tone or 'N/A'}`")
                st.write(f"🗣️ **Comm Style:** `{active_persona.communication_style or 'N/A'}`")
            with pers_col2:
                st.write(f"🔄 **Redirect Acceptance:** `{active_persona.redirect_acceptance if active_persona.redirect_acceptance is not None else 'N/A'}`")
                st.write(f"⚠️ **Interruption Count:** `{active_persona.interruption_count if active_persona.interruption_count is not None else 0}`")
                st.write(f"📏 **Max Sentences:** `{active_persona.max_agent_sentences or 'N/A'}`")
                st.write(f"👤 **Agent Style:** `{active_persona.preferred_agent_style or 'N/A'}`")
                
            st.markdown("<hr style='margin: 12px 0; opacity: 0.15;' />", unsafe_allow_html=True)
            
            # Dialogue/Simulation Settings
            st.markdown("##### ⚙️ Dialogue Controls")
            dial_col1, dial_col2 = st.columns(2)
            with dial_col1:
                st.write(f"⏸️ **Pause Freq:** `{active_persona.pause_frequency or 'N/A'}`")
                st.write(f"📖 **Explanation Depth:** `{active_persona.explanation_depth or 'N/A'}`")
            with dial_col2:
                st.write(f"💡 **Option Strategy:** `{active_persona.option_strategy or 'N/A'}`")
                st.write(f"🚧 **Interruption Handling:** `{active_persona.interruption_handling or 'N/A'}`")
                
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.warning("⚠️ No hyper-persona defined for this customer.")
            
        # Payment Persona traits
        if active_payment_persona:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("<h3 style='margin-top:0; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom:8px; color: #10b981;'>💳 Financial Payment Persona</h3>", unsafe_allow_html=True)
            
            st.write(f"📌 **Financial Profile:** `{active_payment_persona.persona_label}`")
            
            # Ability to pay progress bar
            ability_val = active_payment_persona.ability_to_pay if active_payment_persona.ability_to_pay is not None else 0.5
            st.write(f"💰 **Repayment Capacity (Ability to Pay):** ({int(ability_val * 100)}%)")
            st.progress(float(ability_val))
            
            st.markdown("<hr style='margin: 12px 0; opacity: 0.15;' />", unsafe_allow_html=True)
            
            # Financial metrics sub-grid
            st.markdown("##### 💵 Financial Metrics")
            fin_col1, fin_col2 = st.columns(2)
            with fin_col1:
                st.write(f"💼 **Current Income:** Rs. {int(active_payment_persona.current_income) if active_payment_persona.current_income else 'N/A'}")
                st.write(f"📈 **Income Growth:** {active_payment_persona.income_growth_percent}%")
                st.write(f"📊 **Current Rate:** {active_payment_persona.current_loan_interest_rate}%")
            with fin_col2:
                st.write(f"🏷️ **Eligible New Rate:** {active_payment_persona.eligible_new_loan_interest_rate}%")
                st.write(f"🔄 **Refinance Eligible:** `{'Yes' if active_payment_persona.refinance_eligible else 'No'}`")
                st.write(f"💸 **Est. Monthly Saving:** Rs. {int(active_payment_persona.estimated_monthly_saving) if active_payment_persona.estimated_monthly_saving else 0}")
                
            st.markdown("<hr style='margin: 12px 0; opacity: 0.15;' />", unsafe_allow_html=True)
            
            # Strategy and negotiation details
            st.markdown("##### 🎯 Strategic Recovery Rules")
            st.write(f"🚧 **Payment Barrier:** `{active_payment_persona.payment_barrier}`")
            st.write(f"🤝 **Negotiation Style:** `{active_payment_persona.negotiation_style}`")
            st.write(f"💡 **Preferred Resolution:** `{active_payment_persona.preferred_resolution}`")
            
            st.markdown(f"""
            <div style='background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.2); padding: 12px; border-radius: 8px; margin-top: 10px;'>
                <span style='font-size: 11px; font-weight: 600; color: #10b981; text-transform: uppercase; letter-spacing: 0.5px;'>🎯 Recommended Agent Strategy</span>
                <div style='font-size: 14px; font-weight: 600; color: #ffffff; margin-top: 4px;'>{active_payment_persona.recommended_agent_strategy}</div>
                <div style='font-size: 12px; color: #94a3b8; margin-top: 4px; font-style: italic;'>"{active_payment_persona.agent_instruction}"</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # RIGHT PANEL: Interactive Chatbot Module
    # -------------------------------------------------------------------------
    with dash_col2:
        st.markdown("<div class='glass-card' style='height: 100%; min-height:600px; display:flex; flex-direction:column;'>", unsafe_allow_html=True)
        st.markdown("<h3 style='margin-top:0; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom:8px; color: #00f2fe;'>💬 Interactive Collection Agent</h3>", unsafe_allow_html=True)
        
        # Co-Pilot Conversation Planner Integration
        with st.expander("🧠 Co-Pilot Conversation Planner", expanded=False):
            st.markdown("<p style='color:#94a3b8; font-size:13px; margin-bottom: 12px;'>This interactive co-pilot is guided by the active <code>hyperpersona-conversation-planner</code> skill. It turn-by-turn analyzes the borrower's demographics, overdue loan metrics, and behavioral profile to formulate a tactical speaking plan and suggest the optimal response.</p>", unsafe_allow_html=True)
            
            if st.session_state.planner_report:
                st.markdown("<div style='background: rgba(255, 255, 255, 0.02); padding: 16px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.05); margin-bottom: 15px;'>", unsafe_allow_html=True)
                st.markdown(st.session_state.planner_report)
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("💡 No tactical plan generated yet for this turn. Press the button below to invoke the planner.")
            
            if st.button("🧠 Generate/Refresh Turn-by-Turn Tactics", use_container_width=True):
                with st.spinner("Analyzing profile & compiling tactical plan..."):
                    # Extract history
                    history_payload = []
                    for m in st.session_state.chat_messages:
                        history_payload.append({
                            "sender": m["sender"],
                            "message_text": m["text"]
                        })
                    
                    # Extract last user message if any
                    u_msg = None
                    hist = list(history_payload)
                    if hist and hist[-1]["sender"] == "customer":
                        u_msg = hist[-1]["message_text"]
                        hist.pop()
                        
                    try:
                        report = conversation_planner.generate_planner_analysis(
                            logged_customer,
                            active_loan,
                            active_persona,
                            hist,
                            user_message=u_msg,
                            payment_persona=active_payment_persona
                        )
                        st.session_state.planner_report = report
                        st.rerun()
                    except Exception as e:
                        st.error(f"Planner Error: {str(e)}")
        
        st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
        
        # Get active conversation stage
        current_stage_display = "STAGE 1 — GREETING"
        if st.session_state.active_conversation_id:
            session = session_factory()
            try:
                db_conv = session.query(models.Conversation).filter(
                    models.Conversation.conversation_id == st.session_state.active_conversation_id
                ).first()
                if db_conv and db_conv.current_stage:
                    current_stage_display = db_conv.current_stage
            finally:
                session.close()

        if st.session_state.conversation_started and not st.session_state.conversation_ended:
            st.markdown(f"""
            <div style='background: rgba(0, 242, 254, 0.08); border: 1px solid rgba(0, 242, 254, 0.2); padding: 8px 16px; border-radius: 8px; margin-bottom: 15px; font-weight: 500; font-size: 13px; color: #00f2fe; text-transform: uppercase; letter-spacing: 0.5px;'>
                🛡️ Current Recovery Stage: <strong>{current_stage_display}</strong>
            </div>
            """, unsafe_allow_html=True)

        # State A: Not Started yet
        if not st.session_state.conversation_started:
            st.info("The automated collection bot is ready. Press **Start Conversation** to receive the agent's greeting tailored to this customer's unique persona.")
            
            start_btn = st.button("🚀 Start Chatbot Conversation", use_container_width=True)
            if start_btn:
                # Open DB session and start a transaction
                session = session_factory()
                try:
                    # DB record creation
                    db_conv = conversation_repo.start_conversation(
                        session, 
                        logged_customer.customer_id, 
                        active_loan.loan_id, 
                        active_persona.hyperpersona_id,
                        payment_persona_id=active_payment_persona.payment_persona_id if active_payment_persona else None
                    )
                    
                    # Generate adaptive initial greeting
                    greeting_text = chat_service.generate_chatbot_reply(
                        logged_customer, 
                        active_loan, 
                        active_persona, 
                        conversation_history=[],
                        payment_persona=active_payment_persona
                    )
                    
                    # Save greeting in DB
                    conversation_repo.add_message(
                        session, 
                        db_conv.conversation_id, 
                        "agent", 
                        greeting_text, 
                        detected_intent="GREETING", 
                        sentiment="neutral"
                    )
                    
                    # Set up UI chat buffer and states (only on complete success!)
                    st.session_state.active_conversation_id = db_conv.conversation_id
                    st.session_state.conversation_started = True
                    st.session_state.conversation_ended = False
                    st.session_state.summary_data = None
                    st.session_state.persona_evolution = None
                    st.session_state.planner_report = None
                    st.session_state.chat_messages = [
                        {"sender": "agent", "text": greeting_text, "intent": "GREETING", "sentiment": "neutral"}
                    ]
                    st.rerun()
                except Exception as e:
                    session.rollback()
                    st.session_state.active_conversation_id = None
                    st.session_state.conversation_started = False
                    st.error(f"⚠️ Failed to start conversation: {str(e)}")
                    st.stop()
                finally:
                    session.close()
                    
        # State B: Conversation Active
        elif st.session_state.conversation_started and not st.session_state.conversation_ended:
            # Action Buttons Row
            btn_col1, btn_col2 = st.columns([7, 3])
            with btn_col2:
                end_btn = st.button("🛑 End Conversation & Generate Summary", type="primary", use_container_width=True)
                
            # Display Chat messages
            chat_container = st.container()
            with chat_container:
                for idx, msg in enumerate(st.session_state.chat_messages):
                    if msg["sender"] == "agent":
                        st.markdown(f"""
                        <div class='chat-bubble-agent'>
                            <div class='chat-label-agent'>🤖 FinGuard Collection Bot</div>
                            <div>{msg['text']}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class='chat-bubble-customer'>
                            <div class='chat-label-customer'>👤 You (Simulating {logged_customer.full_name})</div>
                            <div>{msg['text']}</div>
                            <div style='text-align: right;'>
                                <span class='badge-intent'>🔍 Intent: {msg['intent']}</span>
                                <span class='badge-sentiment'>🎭 Sentiment: {msg['sentiment']}</span>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
            # Handle message sending
            customer_reply = st.chat_input("Type customer response here...")
            if customer_reply:
                if customer_reply.strip():
                    session = session_factory()
                    try:
                        # 1. Detect Intent and Sentiment
                        try:
                            intent = intent_detector.detect_intent(customer_reply)
                            sentiment = sentiment_detector.detect_sentiment(customer_reply)
                        except ValueError as e:
                            st.error(f"⚠️ {str(e)}")
                            st.stop()
                        
                        # 2. Add customer message to database
                        conversation_repo.add_message(
                            session, 
                            st.session_state.active_conversation_id, 
                            "customer", 
                            customer_reply, 
                            detected_intent=intent, 
                            sentiment=sentiment
                        )
                        
                        # Add to session state
                        st.session_state.chat_messages.append({
                            "sender": "customer",
                            "text": customer_reply,
                            "intent": intent,
                            "sentiment": sentiment
                        })
                        
                        # 3. Generate Agent Reply
                        # Convert session state messages to simple dict list for history
                        history_payload = []
                        for m in st.session_state.chat_messages[:-1]: # exclude the one we just added to keep logic clean
                            history_payload.append({
                                "sender": m["sender"],
                                "message_text": m["text"]
                            })
                            
                        try:
                            bot_reply_text = chat_service.generate_chatbot_reply(
                                logged_customer, 
                                active_loan, 
                                active_persona, 
                                conversation_history=history_payload, 
                                user_message=customer_reply,
                                payment_persona=active_payment_persona
                            )
                        except ValueError as e:
                            st.error(f"⚠️ {str(e)}")
                            st.stop()
                        
                        # 4. Save agent reply in DB
                        conversation_repo.add_message(
                            session, 
                            st.session_state.active_conversation_id, 
                            "agent", 
                            bot_reply_text, 
                            detected_intent="REPLY", 
                            sentiment="neutral"
                        )
                        
                        # Add to session state
                        st.session_state.chat_messages.append({
                            "sender": "agent",
                            "text": bot_reply_text,
                            "intent": "REPLY",
                            "sentiment": "neutral"
                        })
                        
                        st.session_state.planner_report = None
                        st.rerun()
                    finally:
                        session.close()
            
            # Action: Trigger End of Conversation
            if end_btn:
                session = session_factory()
                try:
                    # Fetch DB objects
                    db_conv = session.query(models.Conversation).filter(
                        models.Conversation.conversation_id == st.session_state.active_conversation_id
                    ).first()
                    db_messages = conversation_repo.get_conversation_messages(session, db_conv.conversation_id)
                    
                    # Generate Summary JSON
                    try:
                        summary_payload = summary_generator.generate_conversation_summary(db_conv, db_messages)
                    except ValueError as e:
                        st.error(f"⚠️ {str(e)}")
                        st.stop()
                    
                    # Persona Learning Engine
                    observed = summary_payload.get("observed_persona", {})
                    db_persona = session.query(models.HyperPersona).filter(
                        models.HyperPersona.hyperpersona_id == db_conv.hyperpersona_id
                    ).first()
                    
                    before_persona_data = {
                        "patience_level": db_persona.patience_level,
                        "resistance_level": db_persona.resistance_level,
                        "interruption_count": db_persona.interruption_count,
                        "emotional_tone": db_persona.emotional_tone
                    }
                    
                    if observed:
                        obs_patience = observed.get("patience", db_persona.patience_level)
                        obs_resistance = observed.get("resistance", db_persona.resistance_level)
                        obs_interruptions = observed.get("interruptions", db_persona.interruption_count)
                        obs_emotion = observed.get("emotion", db_persona.emotional_tone)
                        
                        evolved_patience = round(db_persona.patience_level * 0.7 + obs_patience * 0.3)
                        evolved_resistance = round(db_persona.resistance_level * 0.7 + obs_resistance * 0.3, 2)
                        evolved_interruptions = round(db_persona.interruption_count * 0.7 + obs_interruptions * 0.3)
                        evolved_emotion = obs_emotion
                        
                        db_persona.patience_level = evolved_patience
                        db_persona.resistance_level = evolved_resistance
                        db_persona.interruption_count = evolved_interruptions
                        db_persona.emotional_tone = evolved_emotion
                        
                        st.session_state.persona_evolution = {
                            "before": before_persona_data,
                            "observed": {
                                "patience": obs_patience,
                                "resistance": obs_resistance,
                                "interruptions": obs_interruptions,
                                "emotion": obs_emotion
                            },
                            "after": {
                                "patience_level": evolved_patience,
                                "resistance_level": evolved_resistance,
                                "interruption_count": evolved_interruptions,
                                "emotional_tone": evolved_emotion
                            }
                        }
                    
                    # Persist summary in conversation table
                    conversation_repo.end_conversation(session, db_conv.conversation_id, summary_payload)
                    
                    # If repayment commitment date and amount exist, insert into payment_commitments table
                    intent_type = summary_payload.get("payment_intent")
                    promised_date = summary_payload.get("promised_payment_date")
                    promised_amt = summary_payload.get("promised_amount")
                    
                    has_commitment = False
                    if intent_type in ["promised", "partial"] and promised_date and promised_amt:
                        try:
                            # Verify valid parsing
                            amt_float = float(promised_amt)
                            if amt_float > 0:
                                conversation_repo.create_payment_commitment(
                                    session,
                                    logged_customer.customer_id,
                                    active_loan.loan_id,
                                    db_conv.conversation_id,
                                    amt_float,
                                    promised_date
                                )
                                has_commitment = True
                        except (ValueError, TypeError):
                            pass
                    
                    # Store variables in session state to show on screen
                    summary_payload["_has_commitment_written"] = has_commitment
                    st.session_state.summary_data = summary_payload
                    st.session_state.conversation_ended = True
                    st.rerun()
                finally:
                    session.close()

        # State C: Conversation Ended & Summary Generated
        elif st.session_state.conversation_ended:
            st.success("🔒 Conversation Closed & Analysis Finalized!")
            
            # Display Chat logs in a read-only container
            with st.expander("👁️ View Full Conversation Logs", expanded=False):
                for msg in st.session_state.chat_messages:
                    if msg["sender"] == "agent":
                        st.markdown(f"🤖 **Bot:** {msg['text']}")
                    else:
                        st.markdown(f"👤 **Customer:** {msg['text']} | *[Intent: {msg['intent']}, Sentiment: {msg['sentiment']}]*")
                        
            # Render Persona Evolution Card
            evo_data = st.session_state.get("persona_evolution")
            if evo_data:
                st.markdown("<div style='background: rgba(0, 242, 254, 0.03); border: 1px solid rgba(0, 242, 254, 0.15); padding: 20px; border-radius:12px; margin-bottom:20px;'>", unsafe_allow_html=True)
                st.markdown("<h4 style='margin-top:0; color:#00f2fe;'>🧠 Hyper-Persona Dynamic Evolution Audit</h4>", unsafe_allow_html=True)
                st.write("The FinGuard Persona Learning Engine has observed the borrower's behavior and applied a gradual update to their profile.")
                
                st.markdown(f"""
                <table style='width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13px; text-align: left;'>
                    <thead>
                        <tr style='border-bottom: 1px solid rgba(255,255,255,0.1); color: #94a3b8;'>
                            <th style='padding: 8px;'>Persona Trait</th>
                            <th style='padding: 8px;'>Original State</th>
                            <th style='padding: 8px; color: #f59e0b;'>Observed Behavior</th>
                            <th style='padding: 8px; color: #10b981;'>Evolved State (DB Updated)</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr style='border-bottom: 1px solid rgba(255,255,255,0.05);'>
                            <td style='padding: 8px; font-weight: 500;'>⏳ Patience Level</td>
                            <td style='padding: 8px;'>{evo_data['before']['patience_level']}/10</td>
                            <td style='padding: 8px; color: #f59e0b;'>{evo_data['observed']['patience']}/10</td>
                            <td style='padding: 8px; color: #10b981; font-weight: bold;'>{evo_data['after']['patience_level']}/10</td>
                        </tr>
                        <tr style='border-bottom: 1px solid rgba(255,255,255,0.05);'>
                            <td style='padding: 8px; font-weight: 500;'>🛡️ Resistance Level</td>
                            <td style='padding: 8px;'>{int(evo_data['before']['resistance_level']*100)}%</td>
                            <td style='padding: 8px; color: #f59e0b;'>{int(evo_data['observed']['resistance']*100)}%</td>
                            <td style='padding: 8px; color: #10b981; font-weight: bold;'>{int(evo_data['after']['resistance_level']*100)}%</td>
                        </tr>
                        <tr style='border-bottom: 1px solid rgba(255,255,255,0.05);'>
                            <td style='padding: 8px; font-weight: 500;'>⚠️ Interruption Count</td>
                            <td style='padding: 8px;'>{evo_data['before']['interruption_count']}</td>
                            <td style='padding: 8px; color: #f59e0b;'>{evo_data['observed']['interruptions']}</td>
                            <td style='padding: 8px; color: #10b981; font-weight: bold;'>{evo_data['after']['interruption_count']}</td>
                        </tr>
                        <tr>
                            <td style='padding: 8px; font-weight: 500;'>🗣️ Emotional Tone</td>
                            <td style='padding: 8px;'>{evo_data['before']['emotional_tone']}</td>
                            <td style='padding: 8px; color: #f59e0b;'>{evo_data['observed']['emotion']}</td>
                            <td style='padding: 8px; color: #10b981; font-weight: bold;'>{evo_data['after']['emotional_tone']}</td>
                        </tr>
                    </tbody>
                </table>
                """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

            # Render Summary
            sum_data = st.session_state.summary_data
            if sum_data:
                st.markdown("<div style='background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255,255,255,0.08); padding: 20px; border-radius:12px;'>", unsafe_allow_html=True)
                st.markdown("<h4 style='margin-top:0; color:#00f2fe;'>📊 Conversation Audit Summary</h4>", unsafe_allow_html=True)
                
                st.write(f"📝 **Executive Summary:** {sum_data.get('summary')}")
                st.write(f"❓ **Missed EMI Reason:** `{sum_data.get('missed_emi_reason')}`")
                
                # Payment intent highlight
                intent_color = "#10b981" if sum_data.get('payment_intent') == 'promised' else ("#f59e0b" if sum_data.get('payment_intent') == 'partial' else "#f43f5e")
                st.write(f"📊 **Repayment Intent Status:** <strong style='color:{intent_color};'>{sum_data.get('payment_intent').upper()}</strong>", unsafe_allow_html=True)
                
                # Risk assessment highlight
                risk_color = "#f43f5e" if sum_data.get('risk_assessment') == 'High' else ("#f59e0b" if sum_data.get('risk_assessment') == 'Medium' else "#10b981")
                st.write(f"🛡️ **System Risk Assessment:** <strong style='color:{risk_color};'>{sum_data.get('risk_assessment')}</strong>", unsafe_allow_html=True)
                
                st.write(f"🧭 **Next Recommended Action:** `{sum_data.get('next_action')}`")
                
                st.markdown("<hr style='margin: 12px 0; opacity: 0.15;' />", unsafe_allow_html=True)
                
                # Dual-Persona Analysis Columns
                st.markdown("##### 👥 Dual-Persona Dialogue Analysis")
                audit_col1, audit_col2 = st.columns(2)
                with audit_col1:
                    st.markdown(f"""
                    <div style='background: rgba(129, 140, 248, 0.05); border: 1px solid rgba(129, 140, 248, 0.15); padding: 12px; border-radius: 8px;'>
                        <strong style='color: #818cf8;'>🎭 Behavioral Persona Audit</strong><br>
                        <span style='font-size: 13px; color: #e2e8f0;'>{sum_data.get('behavioural_persona_summary', 'N/A')}</span>
                    </div>
                    """, unsafe_allow_html=True)
                with audit_col2:
                    st.markdown(f"""
                    <div style='background: rgba(16, 185, 129, 0.05); border: 1px solid rgba(16, 185, 129, 0.15); padding: 12px; border-radius: 8px;'>
                        <strong style='color: #10b981;'>💳 Payment Persona Audit</strong><br>
                        <span style='font-size: 13px; color: #e2e8f0;'>{sum_data.get('payment_persona_summary', 'N/A')}</span>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Refinancing & Strategy audit metrics
                st.markdown("##### 💵 Strategic Repayment Metrics")
                ref_discussed = sum_data.get("refinance_discussed", False)
                ref_rate = sum_data.get("refinance_offer_interest_rate")
                ref_savings = sum_data.get("estimated_monthly_saving")
                cust_resp = str(sum_data.get("customer_response_to_refinance", "none")).upper()
                final_res = str(sum_data.get("final_payment_resolution", "none")).upper()
                
                ref_col1, ref_col2, ref_col3 = st.columns(3)
                with ref_col1:
                    st.write(f"🔄 **Refinance Discussed:** `{'Yes' if ref_discussed else 'No'}`")
                    if ref_discussed:
                        st.write(f"🏷️ **Offered Interest Rate:** `{ref_rate}%`")
                        st.write(f"💸 **Est. Monthly Saving:** `Rs. {int(ref_savings) if ref_savings else 0}`")
                with ref_col2:
                    st.write(f"🤝 **Response to Refinance:** `{cust_resp}`")
                with ref_col3:
                    st.write(f"🎯 **Final Resolution Type:** `{final_res}`")
                
                # Check commitment capture
                if sum_data.get("_has_commitment_written"):
                    st.markdown(f"""
                    <div style='background-color: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.3); padding: 12px 16px; border-radius: 8px; margin-top: 15px;'>
                        <strong style='color: #10b981;'>✔️ Repayment Promise Registered!</strong><br>
                        A formal commitment of <strong>Rs. {sum_data.get('promised_amount')}</strong> due on <strong>{sum_data.get('promised_payment_date')}</strong> has been recorded in the <code>payment_commitments</code> database ledger.
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.write("❌ *No repayment commitment captured during this conversation.*")
                st.markdown("</div>", unsafe_allow_html=True)
                
            reset_btn = st.button("🔄 Start New Conversation", use_container_width=True)
            if reset_btn:
                # Reset states
                st.session_state.active_conversation_id = None
                st.session_state.chat_messages = []
                st.session_state.conversation_started = False
                st.session_state.conversation_ended = False
                st.session_state.summary_data = None
                st.session_state.persona_evolution = None
                st.session_state.planner_report = None
                st.rerun()
                
        st.markdown("</div>", unsafe_allow_html=True)
