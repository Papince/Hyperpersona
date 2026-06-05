# FinGuard AI: Hyper-Persona Loan Collection Chatbot

FinGuard AI is a complete, text-based interactive loan EMI collection chatbot built using **Python, SQLite, SQLAlchemy, and Streamlit**. It uses customer, loan, and cognitive hyper-persona profiles to drive empathetic, compliant, and highly personalized collection dialogues.

The chatbot integrates **Google Gemini API** (with OpenAI API fallback and a sophisticated rule-based fallback system if API keys are not supplied) to safely identify intent, analyze emotional sentiment, and write conversation summary audits back to SQLite.

---

## 🚀 Key Features

1. **Secure Customer Login Screen**: Customers log in with their Full Name and Phone Number. An interactive **Demo Credentials & Persona Index** drawer lists all seeded customer credentials for rapid 1-click testing.
2. **Comprehensive Dashboard**: View full borrower demographics, overdue loan grids (Principal, Pending, EMIs, Penalty Charges, Days Past Due, Credit Score, Call Priority), and the active **Hyper-Persona Traits Card** (showing patience, resistance levels, pause frequency, and conversation strategies).
3. **Co-Pilot Conversation Planner**: A premium, collapsible advisor panel guided by the active `hyperpersona-conversation-planner` skill. It provides step-by-step turn-by-turn guidance and drafts the optimal drafted responses based on ranges and metrics.
4. **Hyper-Persona Driven Chatbot**: Start an automated collection session. The bot adjusts its tone, language, response length (obeying `max_agent_sentences`), and negotiation tactics based on the persona.
5. **Real-time Intent & Sentiment Tagging**: Displays colored badges for detected customer intent (e.g. `LOST_JOB`, `MEDICAL_EMERGENCY`, `WANTS_TO_PAY`) and sentiment (e.g. `angry`, `stressed`, `hopeful`) as the dialogue flows.
6. **Session Lock & Summary Audits**: Ending a conversation locks the interface and triggers an automated extraction service. It writes an executive summary, missed payment reason, risk assessment, next action, and captured repayment commitments directly to SQLite.
7. **Graceful Fallbacks**: Fully operational rule-based fallback system if no API keys are present.

---

## 🛠️ Technology Stack

* **Frontend**: Streamlit (with Custom HSL Glassmorphic CSS Styling)
* **Database**: SQLite
* **ORM**: SQLAlchemy
* **AI Intelligence**: Google Gemini API (`google-generativeai`)
* **AI Fallback**: OpenAI API (`openai`)
* **Environment variables**: `python-dotenv`

---

## 📂 Project Structure

```text
loan_chatbot/
├── app.py                     # Main Streamlit user interface & routes
├── database.py                # Database connection, engines, & scoped session manager
├── models.py                  # SQLAlchemy Database Tables & Mappings
├── seed.py                    # Drops tables, recreates, & seeds 10 Indian profiles
├── requirements.txt           # Python library dependencies
├── .env.example               # Template environment configuration file
├── README.md                  # Setup guidelines and system documentation
│
├── skills/
│   └── hyperpersona-conversation-planner/
│       ├── SKILL.md           # Instructions & rules for the hyperpersona planner skill
│       └── agents/
│           └── openai.yaml    # Agent configuration interface for the planner
│
├── services/
│   ├── prompt_builder.py      # Formats parameters into prompt templates
│   ├── chat_service.py        # Generates persona-conforming bot replies
│   ├── conversation_planner.py# Formulates turn-by-turn strategic co-pilot planner guidance
│   ├── intent_detector.py     # Classifies customer's primary intents
│   ├── sentiment_detector.py  # Determines customer's emotional sentiment
│   └── summary_generator.py   # Synthesizes call transcripts into JSON audit records
│
├── repositories/
│   ├── customer_repo.py       # Helper database operations for customers
│   ├── loan_repo.py           # Helper database operations for loans
│   ├── persona_repo.py        # Helper database operations for personas
│   └── conversation_repo.py   # Manages chats, messages, and repayment commitments
│
└── utils/
    └── constants.py           # Stores enums, intent mappings, and fallback response banks
```

---

## 👥 Seeded Indian Borrower Personas

Running `seed.py` creates exactly 10 comprehensive customer profiles reflecting realistic Indian borrowers:

1. **Papince** (Delhi) - **Good Listener & Cooperative Negotiator (Refinance-Eligible)**: Patient, cooperative, detailed explanation preference. Qualifies for a lower interest rate drop from 12% to 10.5% (saves Rs. 1,200/month).
2. **Abhay** (Mumbai) - **Defensive Interrupter (Refinance-Ineligible)**: Impatient, cuts off lines, requires 1-sentence replies. Current interest rate (10.0%) is better than eligible restructure (12.5%). Given 7-day grace period extension.
3. **Amit Patel** (Ahmedabad) - **Angry Customer**: Hostile, irritated by fees, requires high empathy and non-defensive persuasion.
4. **Sunita Reddy** (Hyderabad) - **Stressed Customer**: Anxious due to personal issues, responds to comforting and reassuring styles.
5. **Vikram Singh** (Jaipur) - **Resistant Customer**: High resistance, cold, demands factual statements without over-persuasion.
6. **Kavitha Nair** (Kochi) - **Confused Customer**: Uncertain of dues, needs simple explanations and step-by-step guidance.
7. **Deepak Verma** (Bangalore) - **Cooperative Customer**: Polite, software engineer, intends to clear balance quickly.
8. **Sanjay Gupta** (Kolkata) - **Financially Distressed**: Depressed due to taxi income drop, needs flexible options and minimal pressure.
9. **Meera Iyer** (Chennai) - **Busy Professional**: Corporate lawyer, wants speed, fast-paced discussion, and minimal explanations.
10. **Rohan Deshmukh** (Pune) - **Skeptical Customer**: Retired clerk, suspicious, demands formal credentials and verified loan agreement links.

---

## 🔧 Installation & Setup

### For UNIX / macOS:

```bash
# 1. Clone or navigate to the directory
cd loan_chatbot

# 2. Create a virtual environment
python -m venv venv

# 3. Activate the virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Copy the environment template
cp .env.example .env

# 6. (Optional) Edit the .env file and add your GEMINI_API_KEY or OPENAI_API_KEY
# If left blank, the system automatically uses highly structured, persona-specific fallback banks.

# 7. Seed the database with the 10 Indian customer profiles
python seed.py

# 8. Start the Streamlit application
streamlit run app.py
```

### For Windows:

```cmd
# 1. Navigate to the directory
cd loan_chatbot

# 2. Create a virtual environment
python -m venv venv

# 3. Activate the virtual environment
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Copy the environment template
copy .env.example .env

# 6. (Optional) Open the .env file and paste your API keys:
# GEMINI_API_KEY="your-gemini-key-here"

# 7. Seed the database
python seed.py

# 8. Run the application
streamlit run app.py
```

---

## 🧪 Testing Guidelines

1. **Login**: Open the expandable **Demo Credentials** drawer on the login page. Pick any profile (e.g. *Amit Patel* for Angry, or *Abhay* for Interrupter). Click **Quick Login** next to them to bypass typing.
2. **Start Conversation**: Review the loaded cards on the left showing their profile, outstanding balances, and persona traits. Click **Start Chatbot Conversation** on the right.
3. **Simulate Dialogue**: Type messages into the chat input on behalf of the customer. Notice how:
   - The bot replies in the customer's language preference if specified.
   - The bot respects sentence limit guidelines (e.g., Priya's bot replies with brief 1-sentence queries, Rajesh's bot provides detailed explanations).
   - Real-time **Intent** and **Sentiment** analysis badges immediately populate.
4. **Repayment Commitment**: Type: *"Okay, I will pay Rs. 8000 by next Friday."* (or *"today"* / *"tomorrow"*).
5. **End Conversation**: Click **End Conversation & Generate Summary**. Review the populated call audit cards:
   - Missed EMI reason, risk assessment, next recommended action are extracted.
   - The **Repayment Commitment Promise** box will activate in green, certifying that a formal entry has been appended to the SQLite `payment_commitments` database table.
