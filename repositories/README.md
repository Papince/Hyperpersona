# Repositories Layer 🗄️

This folder contains the database repository modules, which abstract all CRUD (Create, Read, Update, Delete) operations and SQL queries for the SQLAlchemy ORM models. This ensures a clean separation of concerns between data storage and business logic.

## 📂 Contents & Descriptions

1. **`customer_repo.py`**
   * **Purpose**: Handles queries related to the `Customer` database model.
   * **Key Features**:
     * Retrieving all registered borrowers/customers.
     * Fetching specific customer details by their primary key.
     * Performing robust, case-insensitive, and whitespace-trimmed matches on a customer's full name and phone number to handle login authentication.

2. **`loan_repo.py`**
   * **Purpose**: Handles queries related to the `Loan` database model.
   * **Key Features**:
     * Querying active loans associated with a customer ID.
     * Retreving loan metrics including outstanding principal, tenure, overdue EMIs, interest rates, and penalty fees.

3. **`persona_repo.py`**
   * **Purpose**: Handles queries related to the `HyperPersona` database model.
   * **Key Features**:
     * Fetching the active borrower recovery persona (cognitive trait mix, communication style, etc.) linked to a customer.
     * Enabling the chatbot to load specific communication behaviors dynamically (e.g., Interruptive vs. Good Listener).

4. **`conversation_repo.py`**
   * **Purpose**: Coordinates complex stateful operations for dialogue management, messaging history, and collection metrics.
   * **Key Features**:
     * **Dialogue Lifecycle**: Handles starting conversations, changing status (e.g., `IN_PROGRESS`, `COMPLETED`), and tracking stage transitions (e.g., Greeting to Commitment).
     * **Message Archival**: Records every message with associated timestamps, sender roles (customer or agent), and real-time intent/sentiment classifications.
     * **Call Auditing**: Finalizes conversations by unpacking structured summary payload JSON (repayment barriers, promised date, promised amount, summary, and next action) into database fields.
     * **Commitment Tracking**: Creates explicit `PaymentCommitment` tracking rows when a customer promises a payment, facilitating financial ledger tracking.
