# 🏆 FinGuard AI: Hyper-Persona Loan Collection Chatbot (Master Documentation)

Welcome to the comprehensive, detailed master reference manual for **FinGuard AI**. This document provides an exhaustive, line-by-line review of the system's architecture, data models, psychological persona matrices, service layers, and co-pilot planner interfaces.

---

## 📖 1. System Vision & Purpose

Debt recovery in financial services is traditionally a high-stress, confrontational process. **FinGuard AI** is a state-of-the-art conversational simulator designed to train collection agents and automate empathetic, legally-compliant negotiation dialogues.

By combining **cognitive borrower hyper-personas** with real-time **Turn-by-Turn Co-Pilot Advisor Guidance**, the system enables:
1. **Empathetic Outreach**: Adapts the conversation's tone, pacing, language, and options based on the customer's financial or personal distress.
2. **Behavioral Alignment**: Simulates various customer responses—from aggressive interrupters to anxious or skeptical retirees—demanding tailored agent negotiation tactics.
3. **Automated Auditing**: At the end of each session, a semantic summary generator compiles an executive audit containing payment intent categories, reasons for default, and legal commitments.

---

## 🏗️ 2. Architectural Design

FinGuard AI is built using a clean **Modular Layered Architecture** that separates data models, database operations, business services, and user interfaces:

```mermaid
graph TD
    UI[Streamlit Frontend: app.py] --> Services[Services Layer: services/]
    UI --> Repos[Repositories Layer: repositories/]
    Services --> Repos
    Repos --> DB[(SQLite Database: loan_chatbot.db)]
    Services --> LLM[LLM Engines: Gemini / OpenAI]
    Services --> RuleEngine[Rule-Based Fallback Engine]
```

### The 4 Architectural Layers:
1. **User Interface Layer (`app.py`)**: Built with Streamlit, custom HSL glassmorphic CSS tokens, login drawers, live dialogue simulator containers, real-time intent/sentiment badge renderings, and a collapsible co-pilot advisor.
2. **Services Layer (`services/`)**: Orchestrates cognitive intelligence (Intent detection, Sentiment analysis, Prompt compilation, Dialogue generation, and Session auditing).
3. **Repositories Layer (`repositories/`)**: Abstracted SQLAlchemy queries that shield the database schema from UI or services code.
4. **Utilities & Constants Layer (`utils/`)**: Governs taxonomic lists, greeting tables, and dynamic fallback text banks.

---

## 📂 3. Directory & File Breakdown

Below is the complete project directory structure and the exact technical responsibility of each component:

```text
loan_chatbot/
├── app.py                       # Core entry point. Coordinates routing, session states, and UI rendering.
├── database.py                  # Initialises SQLite engines, manages ORM sessions, and transaction scopes.
├── models.py                    # Houses SQLAlchemy Declarative Base classes mapping python objects to SQL.
├── seed.py                      # Recreates clean database tables and seeds 10 deep Indian borrower profiles.
├── requirements.txt             # Project library package manifest.
├── .env                         # Local secrets file (GEMINI_API_KEY, OPENAI_API_KEY, GROQ_API_KEY).
├── .env.example                 # Template highlighting required configuration variables.
├── schema.md                    # DB Schema Quick Reference.
├── PROJECT_DETAILS.md           # This exhaustive master documentation file.
│
├── repositories/                # Database Access Objects (DAOs) Layer
│   ├── customer_repo.py         # Performs customer credential verification and generic customer queries.
│   ├── loan_repo.py             # Queries outstanding financial and tenure details for a customer.
│   ├── persona_repo.py          # Pulls the active cognitive behavioral traits for the customer.
│   └── conversation_repo.py     # Starts sessions, appends dialogue rows, and updates summary ledger columns.
│
├── services/                    # Business Logic & AI Layer
│   ├── prompt_builder.py        # Compiles dynamic customer facts and parameters into system prompt blocks.
│   ├── chat_service.py          # Generates conversational bot replies (respecting sentence limits).
│   ├── conversation_planner.py  # Calculates turn-by-turn strategic co-pilot advisor markdown advice.
│   ├── intent_detector.py       # Determines the core purpose of a customer's message (14 intents).
│   ├── sentiment_detector.py    # Tracks real-time emotional state of the customer (7 sentiments).
│   └── summary_generator.py     # Parses final conversations into audited JSON recovery summaries.
│
├── skills/                      # Cognitive Agent Strategy Layer
│   └── hyperpersona-conversation-planner/
│       ├── SKILL.md             # Theoretical reasoning and prompt instructions for the planner skill.
│       └── agents/
│           └── openai.yaml      # Structured configuration profile for the planner model.
│
└── utils/                       # Common Utilities
    └── constants.py             # Global intent arrays, emotional scales, and static template dictionaries.
```

---

## 🗄️ 4. Database Schema & Cascading Deletes

The system runs on **SQLite** managed via **SQLAlchemy ORM**. The structure consists of 7 tables linked by cascading foreign keys:

```mermaid
erDiagram
    customers ||--|| loans : has
    customers ||--|| hyper_personas : uses
    customers ||--o{ payment_personas : has
    loans ||--o{ payment_personas : links
    customers ||--o{ conversations : starts
    customers ||--o{ payment_commitments : promises
    loans ||--o{ conversations : logs
    loans ||--o{ payment_commitments : logs
    hyper_personas ||--o{ conversations : shapes
    payment_personas ||--o{ conversations : guides
    conversations ||--o{ messages : archives
    conversations ||--o{ payment_commitments : ledger
```

### Table Specifications:

#### A. `customers` Table
Stores contact profiles for Indian borrowers.
* `customer_id` (`INTEGER PRIMARY KEY`): Unique customer identifier.
* `full_name` (`String`, `nullable=False`): Customer name (used for authentication).
* `phone_number` (`String`): Customer phone (used for authentication).
* `national_id` (`String`): Masked unique government identity number.
* `city` (`String`): Customer's residential city.
* `occupation` (`String`): Current job profile.
* `preferred_language` (`String`): Language requested for communications.

#### B. `loans` Table
Stores financial ledgers, rates, and default statuses.
* `loan_id` (`INTEGER PRIMARY KEY`)
* `customer_id` (`ForeignKey` $\rightarrow$ `customers.customer_id`, `ondelete='CASCADE'`)
* `loan_type` (`String`): e.g., Personal Loan, Auto Loan.
* `principal_amount` (`Float`): Original capital borrowed.
* `pending_amount` (`Float`): Total capital remaining.
* `emi_amount` (`Float`): Standard monthly installment amount.
* `emi_paid_count` / `emi_pending_count` (`Integer`): Track installment milestones.
* `due_date` (`Date`): Standard monthly installment due date.
* `days_past_due` (`Integer`): Days delinquent since unpaid due date.
* `credit_score` (`Integer`): Customer's current bureau rating.
* `risk_level` (`String`): High/Medium/Low collection vulnerability.
* `penalty_charges` (`Float`): Accumulated penalty interest or late fees.
* `interest_rate` (`Float`): APR percentage.

#### C. `hyper_personas` Table
Stores cognitive and behavioral configurations that govern the chatbot's artificial personality.
* `hyperpersona_id` (`INTEGER PRIMARY KEY`)
* `customer_id` (`ForeignKey` $\rightarrow$ `customers.customer_id`, `ondelete='CASCADE'`)
* `persona_name` (`String`): Readable persona label.
* `payment_persona` (`String`): Financial willingness tier (`strict`, `lenient`, `neutral`).
* `human_persona` (`String`): Core personality styling (`cautious`, `aggressive`).
* `listens_patiently` / `interrupts_often` (`Boolean`): Conversational listening filters.
* `patience_level` (`Integer`, `0` to `10`): Dynamic thresholds for pushback tolerance.
* `resistance_level` (`Float`, `0.00` to `1.00`): Probability of rejecting the agent's initial negotiation terms.
* `max_agent_sentences` (`Integer`, `1` to `5`): Instruction restricting the agent's sentence length.

#### D. `payment_personas` Table
Stores strategic and financial configurations that guide the chatbot's repayment negotiations.
* `payment_persona_id` (`INTEGER PRIMARY KEY`)
* `customer_id` (`ForeignKey` $\rightarrow$ `customers.customer_id`, `ondelete='CASCADE'`)
* `loan_id` (`ForeignKey` $\rightarrow$ `loans.loan_id`, `ondelete='CASCADE'`)
* `persona_label` (`String`): Visual name identifying the financial profile archetype.
* `ability_to_pay` (`Float`, `0.00` to `1.00`): Feasibility index representing financial buffer.
* `current_income` (`Float`): Documented customer monthly earnings.
* `income_growth_percent` (`Float`): Annual percentage income increase.
* `current_loan_interest_rate` (`Float`): Interest rate of the borrower's active loan.
* `eligible_new_loan_interest_rate` (`Float`): REST interest rate borrower qualifies for.
* `refinance_eligible` (`Boolean`): Set to `True` if current interest rate is higher than new eligible rate.
* `estimated_monthly_saving` (`Float`): Estimated monthly savings if they choose to refinance.
* `payment_barrier` (`String`): Core source of non-payment (e.g., `salary_delay`, `working_capital_delay`).
* `negotiation_style` (`String`): Direct bargaining tone.
* `preferred_resolution` (`String`): Preferred resolution strategy (e.g. `refinance`, `extension`).
* `recommended_agent_strategy` (`String`): Strategic agent advice displayed on sidebar.
* `agent_instruction` (`String`): Hard-coded prompt instructions that override fallback settings.

#### E. `conversations` Table
Tracks recovery dialog sessions and stores post-call analysis summaries.
* `conversation_id` (`INTEGER PRIMARY KEY`)
* `customer_id` (`ForeignKey` $\rightarrow$ `customers.customer_id`, `ondelete='CASCADE'`)
* `loan_id` (`ForeignKey` $\rightarrow$ `loans.loan_id`, `ondelete='CASCADE'`)
* `hyperpersona_id` (`ForeignKey` $\rightarrow$ `hyper_personas.hyperpersona_id`, `ondelete='CASCADE'`)
* `payment_persona_id` (`ForeignKey` $\rightarrow$ `payment_personas.payment_persona_id`, `ondelete='SET NULL'`, `nullable=True`)
* `status` (`String`, default `'IN_PROGRESS'`): Cycle status (`IN_PROGRESS`, `COMPLETED`).
* `current_stage` (`String`): Current dialogue milestone.
* `summary` (`String`): Semantic narrative written by post-call AI auditor.
* `payment_intent` (`String`): Outcome prediction.
* `promised_payment_date` (`Date`) / `promised_amount` (`Float`): Extracted promise metrics.

#### F. `messages` Table
Saves all text dialogue history.
* `message_id` (`INTEGER PRIMARY KEY`)
* `conversation_id` (`ForeignKey` $\rightarrow$ `conversations.conversation_id`, `ondelete='CASCADE'`)
* `sender` (`String`): `'customer'` or `'agent'`.
* `message_text` (`String`, `nullable=False`)
* `detected_intent` (`String`): Intents classified in real-time.
* `sentiment` (`String`): Sentiments classified in real-time.

#### G. `payment_commitments` Table
Serves as an official financial ledger recording repayment promises.
* `commitment_id` (`INTEGER PRIMARY KEY`)
* `customer_id` (`ForeignKey` $\rightarrow$ `customers.customer_id`, `ondelete='CASCADE'`)
* `loan_id` (`ForeignKey` $\rightarrow$ `loans.loan_id`, `ondelete='CASCADE'`)
* `conversation_id` (`ForeignKey` $\rightarrow$ `conversations.conversation_id`, `ondelete='CASCADE'`)
* `promised_amount` (`Float`)
* `promised_date` (`Date`)
* `commitment_status` (`String`, default `'ACTIVE'`): `ACTIVE`, `MET`, or `BROKEN`.

---

### 🌊 The Domino Effect: On Delete Cascade
The schema utilizes explicit `ondelete='CASCADE'` constraints inside SQLAlchemy classes. 

If a row is deleted from the `customers` table, the database cascades that deletion down to keep the system database clean of "orphaned" records:

1. **Delete Borrower Profile** (`customers` table)
2. $\rightarrow$ **Deletes** outstanding active `loans` rows.
3. $\rightarrow$ **Deletes** customer's behavioral `hyper_personas` traits.
4. $\rightarrow$ **Deletes** customer's strategic `payment_personas` configurations.
5. $\rightarrow$ **Deletes** `conversations` sessions.
6. $\rightarrow$ **Deletes** associated dialogue `messages` transcripts.
7. $\rightarrow$ **Deletes** formal ledger rows in `payment_commitments`.

---

## 🧠 5. The 10 Seeded Indian Borrower Personas

Running `seed.py` populates your SQLite database with exactly **10 distinct customer archetypes**. Each profile has a specialized mix of behavioral and financial traits:

### 1. **Papince** (Delhi)
* **Archetype**: Good Listener & Cooperative Negotiator (Refinance-Eligible)
* **Traits**: Patience: `9`, Resistance: `0.70`, Interest Rate: `12.0%` (Eligible: `10.5%`)
* **Behavior**: Highly polite and cooperative business owner. Listens patiently, expects details, and can be convinced to pay if offered a restructuring solution that saves him money.
* **Agent Strategy**: Pitch an interest rate reduction from 12.0% to 10.5% to save him Rs. 1,200 per month on his personal loan. Maintain an empathetic, detailed, coaching tone.

### 2. **Abhay** (Mumbai)
* **Archetype**: Defensive Interrupter (Refinance-Ineligible)
* **Traits**: Patience: `3`, Resistance: `0.70`, Interest Rate: `10.0%` (Eligible Restructure: `12.5%`)
* **Behavior**: Highly impatient, speaks in broken fragments, and frequently interrupts the agent. Refinancing is ineligible since his current rate (10.0%) is better than the new market rate (12.5%). Demands extremely brief statements and gets frustrated by long speeches.
* **Agent Strategy**: Strict **1-sentence replies** (`max_agent_sentences` set to `1`). Avoid long introductions. Do NOT pitch refinancing. Instead, offer a 7-day grace period extension without penalties to accommodate his salary delay.

### 3. **Amit Patel** (Ahmedabad)
* **Archetype**: Angry Customer
* **Traits**: Patience: `1`, Resistance: `0.90`
* **Behavior**: Extremely hostile, easily triggered by penalty charges and previous call frequency.
* **Agent Strategy**: Do not defend the bank or argue. Acknowledge their anger immediately, use high-empathy keywords, waive minor non-base charges if needed, and secure the base payment.

### 4. **Sunita Reddy** (Hyderabad)
* **Archetype**: Stressed Customer
* **Traits**: Patience: `7`, Resistance: `0.40`
* **Behavior**: Anxious, stressed due to family health matters. Fearful of legal notices or credit score updates.
* **Agent Strategy**: Use a calm, reassuring, and supportive voice. Explain that FinGuard's goal is to prevent stress, offer a split EMI option, and reassure her of safety.

### 5. **Vikram Singh** (Jaipur)
* **Archetype**: Resistant Customer
* **Traits**: Patience: `5`, Resistance: `0.95`
* **Behavior**: Stubborn, cold, and highly skeptical of collection efforts. Unwilling to share personal context.
* **Agent Strategy**: Avoid over-friendliness or emotional pleading. Rely strictly on facts, due dates, contract numbers, and clear financial terms.

### 6. **Kavitha Nair** (Kochi)
* **Archetype**: Confused Customer
* **Traits**: Patience: `8`, Resistance: `0.30`
* **Behavior**: Overwhelmed by numbers, outstanding penalties, and repayment schedules.
* **Agent Strategy**: Break down calculations. Clarify exactly what is the base EMI, what is the penalty, and what needs to be paid. Offer clear, single-choice actions.

### 7. **Deepak Verma** (Bangalore)
* **Archetype**: Cooperative Customer
* **Traits**: Patience: `9`, Resistance: `0.10`
* **Behavior**: Highly professional software engineer, polite, wants to resolve the default immediately to safeguard his excellent credit rating.
* **Agent Strategy**: Express appreciation for their cooperativeness. Provide direct payment link explanations and log an official commitment immediately.

### 8. **Sanjay Gupta** (Kolkata)
* **Archetype**: Financially Distressed Customer
* **Traits**: Patience: `6`, Resistance: `0.50`
* **Behavior**: Experiencing severe income drops. Despondent but polite. Wants to pay but lacks funds.
* **Agent Strategy**: High-empathy coach. Do not demand immediate full payment. Offer extensions, or outline flexible, low-cost token payment options.

### 9. **Meera Iyer** (Chennai)
* **Archetype**: Busy Professional
* **Traits**: Patience: `3`, Resistance: `0.60`
* **Behavior**: Corporate lawyer, values speed above all else. Short-spoken, asks for direct links, rejects small talk.
* **Agent Strategy**: Speak fast, cut out introductory sentences, state the figure, and ask for a payment confirmation timestamp.

### 10. **Rohan Deshmukh** (Pune)
* **Archetype**: Skeptical Customer
* **Traits**: Patience: `5`, Resistance: `0.80`
* **Behavior**: Suspicious of spam and digital fraud. Demands official identity verifications before confirming security details.
* **Agent Strategy**: Maintain high formality. Provide formal bank credentials and offer to send official SMS alerts before asking for repayment confirmations.

---

## 🧠 6. Co-Pilot Conversation Planner & Skill Integration

Guided by [SKILL.md](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/skills/hyperpersona-conversation-planner/SKILL.md), the system integrates an active, Turn-by-Turn advisor component inside the application interface.

### The 5-Step Analytical Methodology:
When you click **Generate/Refresh Turn-by-Turn Tactics** during an active conversation, the Co-Pilot runs through a five-step analysis:
1. **Identify the Persona Match**: Cross-references customer demographics with target archetypes.
2. **Assess the Current Stage**: Evaluates the dialogue's state-machine stage (Greeting $\rightarrow$ Verification $\rightarrow$ Explanation $\rightarrow$ Negotiation $\rightarrow$ Commitment $\rightarrow$ Outro/Transfer).
3. **Review Conversation Rules**: Evaluates active limitations (such as maximum sentences or tone preferences).
4. **Formulate Next-Step Goal**: States the immediate milestone goals.
5. **Suggest Co-Pilot Reply**: Drafts a copy-pasteable, compliant, and highly tactical response.

### Automatic Cache Clearing:
To prevent stale guidance, the planner automatically resets its stored advice whenever:
* You log out or switch customer profiles.
* A new session starts.
* The customer sends a new message (the planner clears and prompts the user to refresh tactics for the fresh turn).

---

## 🔑 7. AI & Fallback Strategy

The application includes robust fallbacks to ensure it is always operational:

```text
                  [Is Gemini API Key Provided?]
                           /        \
                        [Yes]       [No]
                        /              \
         [Query Google Gemini API]   [Is OpenAI API Key Provided?]
                                              /        \
                                           [Yes]       [No]
                                           /              \
                            [Query OpenAI API]   [Local Rule-Based Fallback Engine]
```

### The Rule-Based Fallback Engine
If no API keys are configured, the system activates a rule-based engine:
* **Intent & Sentiment Detection**: Performs local regular expression keyword matching on text (e.g. keywords like `"job"`, `"fired"`, `"layoff"` map to `LOST_JOB`).
* **Advisor Co-Pilot Generation**: Synthesizes a structured markdown report by checking patience, resistance, and due metrics in real-time, matching the formatting rules of `SKILL.md` exactly.
* **Chat Replier**: Selects pre-constructed templates from `utils/constants.py` and interpolates them dynamically with the logged borrower statistics (e.g., name, EMI amounts, due dates, credit score).

---

## 🧪 8. Verification & Local Testing Guide

To verify your installation and trace a standard user journey:

1. **Database Setup**: Run `python seed.py` to ensure your database is populated with the 10 profiles.
2. **Launch Dashboard**: Start the interface by running `streamlit run app.py`.
3. **Login Integration**:
   * Open the **Demo Credentials** drawer on the Login screen.
   * Pick **Abhay** (Frequent Interrupter) and click **Quick Login**.
4. **Co-Pilot Setup**:
   * Expand the **🧠 Co-Pilot Conversation Planner** expander on the right.
   * Click **Generate/Refresh Turn-by-Turn Tactics** to inspect the 5 contract sections.
5. **Dialogue Simulation**:
   * Click **Start Chatbot Conversation** to open the simulator.
   * Send a greeting. Note how the chatbot's response respects the short sentence limit (max 2 sentences) specified by Abhay's persona.
6. **Intent Testing**:
   * Send: *"I cannot pay my EMI because I lost my job last week."*
   * Verify that the detected intent badge immediately flags **`LOST_JOB`** and the sentiment badge flags **`stressed`** or **`negative`**.
7. **Repayment Promising**:
   * Send: *"I can arrange Rs 5000 next Monday."*
   * Verify that the intent tags update to **`PARTIAL_PAYMENT`** or **`WANTS_TO_PAY`**.
8. **End & Audit**:
   * Click **End Conversation & Generate Summary**.
   * Verify that the chat locks, the call audit sections populate, and the **Repayment Commitment Promise** logs a database record showing Rs 5000 on the promised date.
