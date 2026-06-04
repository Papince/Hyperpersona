# Services Layer 🧠

This folder contains the core backend services that drive the chatbot's cognitive intelligence, decision engines, and conversational capabilities.

## 📂 Contents & Descriptions

1. **`chat_service.py`**
   * **Purpose**: Generates the primary conversation replies using configured LLMs (Gemini/OpenAI) or applies a structured rule-based fallback if no API keys are present.
   * **Key Features**: Guarantees compliance with dynamic sentence limits (`max_agent_sentences`) using smart punctuation-based text truncation.

2. **`conversation_planner.py`**
   * **Purpose**: Formulates the turn-by-turn strategic co-pilot planner guidance strictly following the guidelines and output contract of the active `hyperpersona-conversation-planner` skill.
   * **Output**: Produces a structured 5-section report outlining customer matching, loan snapshots, hyperpersona evaluations, agent communication rules, and a suggested reply.

3. **`intent_detector.py`**
   * **Purpose**: Analyzes the customer's response and classifies it into one of the key repayment intents (e.g. `LOST_JOB`, `MEDICAL_EMERGENCY`, `WANTS_TO_PAY`).

4. **`sentiment_detector.py`**
   * **Purpose**: Evaluates the borrower's emotional state (e.g. `angry`, `stressed`, `hopeful`, `neutral`) from their input text in real-time.

5. **`summary_generator.py`**
   * **Purpose**: Extracts key facts from completed conversations and compiles structured call-audit JSON metadata, including repayment barriers and dynamic persona evolutions.

6. **`prompt_builder.py`**
   * **Purpose**: Interpolates current customer data, loan details, behavioral profiles, and active workflow stages to construct the Master Recovery System Prompt.
