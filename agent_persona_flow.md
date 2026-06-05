# FinGuard AI: Dynamic Persona Evaluation & Proactive Conversation Flow

This document details the underlying engineering architecture of the **FinGuard AI Repayment Chatbot**, specifically detailing how customer personas are evaluated, loaded upon secure authentication, and fed directly to the AI cognitive engine to proactively initiate tailored collection dialogues.

---

### 🏗️ Dynamic Dual-Persona Flow Diagram

The sequence below illustrates the automated cycle from login authentication, database retrieval of the dual-persona profiles, to the proactive outbound greeting:

```mermaid
sequenceDiagram
    autonumber
    actor Customer as 👤 Borrower (e.g., Papince or Abhay)
    participant UI as 🎨 app.py (Streamlit Frontend)
    participant DB as 🗄️ SQLite Database
    participant Service as ⚙️ Chat Service & Prompt Builder
    participant LLM as 🧠 AI Engine (Gemini / OpenAI)

    %% Stage 1: Login
    Customer->>UI: Enters registered Name & Phone Number
    UI->>DB: Queries Customer table case-insensitively
    DB-->>UI: Matches credentials and returns Customer ID
    
    %% Stage 2: Extraction
    UI->>DB: Fetches Loan, HyperPersona (Behavioral), & PaymentPersona (Financial)
    DB-->>UI: Instantiates row data objects
    Note over UI: Stores objects in Streamlit Session State<br/>(st.session_state.logged_in_customer_id)

    %% Stage 3: Proactive Outbound Calling
    Customer->>UI: Clicks "Start Chatbot Conversation"
    UI->>DB: Creates and writes 'IN_PROGRESS' Conversation row
    UI->>Service: Calls generate_chatbot_reply(customer, loan, persona, payment_persona)
    Service->>LLM: Formats detailed System Prompt with both persona layers
    LLM-->>Service: Generates proactive greeting (respecting sentence counts)
    Service-->>UI: Renders greeting in agent chat bubble
    UI->>DB: Appends greeting to messages table as first entry
```

---

## 📂 Key Architecture Modules

### 1. The Evaluation Phase (Database Setup)
*   **Source File**: [`loan_chatbot/seed.py`](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/seed.py)
*   **How it works**: Before any session, the system evaluates the customer's behavioral and financial profiles, seeding them into SQLite tables `hyper_personas` and `payment_personas` respectively.
    *   **Papince** is seeded with cooperative behavioral traits (high redirect acceptance `0.92`, patient tone, detailed `max_agent_sentences=3`) and a highly-liquid financial strategy (ability to pay `0.75`, interest rate `12.0%` vs. eligible restructure `10.5%`, making him **refinance-eligible**).
    *   **Abhay** is seeded with combative behavioral traits (low patience, high interruptions `interruption_count=6`, brief `max_agent_sentences=1`) and a salary-delayed financial strategy (ability to pay `0.90`, current rate `10.0%` is lower than restructure rate `12.5%`, making him **refinance-disqualified**).

### 2. The Extraction & State Injection Phase (User Login)
*   **Source File**: [`loan_chatbot/app.py`](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/app.py)
*   **How it works**: 
    1.  When credentials are input, the app calls [`repositories/customer_repo.py`](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/repositories/customer_repo.py) to run:
        ```python
        matched_customer = customer_repo.get_customer_by_credentials(session, login_name, login_phone)
        ```
    2.  Once authenticated, Streamlit's reactive loop triggers the `get_db_data()` function:
        ```python
        def get_db_data():
            ...
            if st.session_state.logged_in_customer_id:
                customer = customer_repo.get_customer_by_id(session, st.session_state.logged_in_customer_id)
                loan = loan_repo.get_loan_by_customer_id(session, customer.customer_id)
                persona = persona_repo.get_persona_by_customer_id(session, customer.customer_id)
                payment_persona = payment_persona_repo.get_payment_persona_by_customer_and_loan(session, customer.customer_id, loan.loan_id)
                return customers, customer, loan, persona, payment_persona
        ```
    3.  This retrieves both behavioral and financial models from SQLite and loads them into memory.

### 3. The Proactive Communication Phase (Outbound Contact)
*   **Source File**: [`loan_chatbot/services/chat_service.py`](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/services/chat_service.py)
*   **How it works**:
    1.  The agent acts proactively without waiting for the customer's text. Clicking **"Start Chatbot Conversation"** triggers the initial call flow.
    2.  `chat_service.generate_chatbot_reply()` receives the loaded database objects (`customer`, `loan`, `persona`, `payment_persona`).
    3.  [`services/prompt_builder.py`](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/services/prompt_builder.py) dynamically structures the system guidelines based on these database records:
        ```python
        system_prompt = build_system_prompt(customer, loan, persona, payment_persona)
        ```

---

## 🔬 Comparison: Dynamic Persona Adaptation in Action

Because the prompt is structured on-the-fly using the database fields rather than hardcoded scripts, the AI adapts completely between different accounts:

### Scenario A: Papince (Detailed & Patient + Refinance-Eligible)
*   **Loaded Database Metrics**:
    *   `max_agent_sentences = 3`
    *   `explanation_depth = "detailed"`
    *   `option_strategy = "multiple_options"`
    *   `interruption_handling = "listen"`
    *   `refinance_eligible = True` (Current: `12.0%` vs. Restructure: `10.5%`)
    *   `recommended_agent_strategy = "Lower Rate Offer"`
*   **AI Agent Greeting & Behavior**:
    *   *System Guideline*: *"Begin with a complete, warm professional introduction... Use detailed paragraphs up to 3 sentences long. Pitch an interest rate drop from 12.0% to 10.5% to save him Rs. 1,200 per month."*
    *   *Generated Greeting & Pitch*: `"Good morning! May I speak with Mr. Papince? This is Riya calling from FinServe Recovery Department regarding your personal loan account. I see that your current interest rate is 12%, but I am glad to let you know that you are eligible to restructure at a lower interest rate of 10.5%, saving you Rs. 1,200 per month. Is this a good time to discuss this option?"`

### Scenario B: Abhay (Brief & Interruptive + Refinance-Ineligible)
*   **Loaded Database Metrics**:
    *   `max_agent_sentences = 1`
    *   `explanation_depth = "brief"`
    *   `option_strategy = "one_option"`
    *   `interruption_handling = "yield"`
    *   `refinance_eligible = False` (Current: `10.0%` vs. Restructure: `12.5%`)
    *   `recommended_agent_strategy = "Grace Period Offer"`
*   **AI Agent Greeting & Behavior**:
    *   *System Guideline*: *"Open with an ultra-brief, single phrase check. For example: 'Good morning. Mr. Abhay?' Then wait for response. Do NOT offer refinancing as his current rate is better than the restructuring rate. Offer a 7-day grace period extension without penalties due to his salary delay."*
    *   *Generated Greeting & Continuation*:
        *   *Agent*: `"Good morning. Mr. Abhay?"`
        *   *Customer*: *"Yes, what is it? I'm busy."*
        *   *Agent*: `"I am calling regarding your overdue EMI, and I can offer a 7-day penalty-free extension to accommodate your salary delay."`
    *   *Dialogue Continuation*: The agent continues using only 1 sentence at a time, asking permission before explaining terms (*e.g., "But one thing - may I say?"*), preventing Abhay from cutting off lengthy explanations while staying strictly within the grace-period strategy.
