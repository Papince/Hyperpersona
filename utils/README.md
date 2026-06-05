# Utilities Layer 🛠️

This folder contains utility helper modules, system-wide configuration tokens, taxonomy tables, and rule-based fallback templates used throughout the chatbot application.

## 📂 Contents & Descriptions

1. **`constants.py`**
   * **Purpose**: Serves as the central registry for conversation taxonomy, sentiment profiles, and local rule-based response tables.
   * **Key Components**:
     * **`INTENTS`**: A defined array of 14 key repayment-related intents used to classify customer utterances (e.g., `WANTS_TO_PAY`, `MEDICAL_EMERGENCY`, `LOST_JOB`, `DISPUTES_AMOUNT`).
     * **`SENTIMENTS`**: An emotional palette array (e.g., `positive`, `neutral`, `angry`, `stressed`, `frustrated`) to categorize the real-time emotional state of the customer.
     * **`GREETINGS_BY_PERSONA`**: A dictionary containing rich, highly personalized greeting message templates tailored to specific borrower recovery hyper-personas (e.g., Cooperative, Busy Professional, Skeptical Customer).
     * **`FALLBACK_REPLIES`**: Complete, dynamically interpolation-ready response templates mapped to each intent. This ensures that even in offline/rule-based mode, the chatbot can formulate customized, context-aware, non-hardcoded recovery statements using the customer's live loan details.
