# FinGuard AI: Payment Persona Layer Integration Plan

This document details the blueprint and checklist for implementing the **Payment Persona** layer within the FinGuard AI loan collection chatbot application.

---

## 🛠️ Overview of Changes

1. **SQLAlchemy Models (`models.py`)**:
   * Create `PaymentPersona` model.
   * Add 1-to-many relationships in `Customer` and `Loan` pointing to `PaymentPersona`.
   * Add optional foreign key `payment_persona_id` and relationship in `Conversation`.

2. **Repository Layer (`repositories/payment_persona_repo.py` & `conversation_repo.py`)**:
   * Implement database query wrappers for fetching, creating, and updating payment personas.
   * Update conversation starter code to accept and persist `payment_persona_id`.

3. **Prompt Builder (`services/prompt_builder.py`)**:
   * Revise `build_system_prompt` to dynamically build the structured `BEHAVIOURAL PERSONA` and `PAYMENT PERSONA` prompt blocks.
   * Inject strategic negotiation behavior rules based on refinance eligibility, income growth, payment barriers, and negotiation styles.

4. **Chat Service (`services/chat_service.py`)**:
   * Update `generate_chatbot_reply` to load and pass the active payment persona to the prompt builder.

5. **Summary Generator (`services/summary_generator.py`)**:
   * Update conversation summarization to extract behavioral summaries, payment summaries, refinance discussed flags, and estimated savings.

6. **Database Seeding (`seed.py`)**:
   * Inject realistic payment persona configurations for all 10 demo customers (including ability to pay, income metrics, refinance settings, and tailored agent guidelines).

7. **Streamlit UI Dashboard (`app.py`)**:
   * Load active payment persona for the logged-in customer.
   * Link `payment_persona_id` to conversations during start up.
   * Display a high-fidelity glassmorphic **Payment Persona Card** on the sidebar or left panel detailing the customer's financial profile and the recommended agent strategy.
   * Pass active payment persona parameters into the co-pilot conversation planner.

---

## 📅 Implementation Checklist

- [x] Modify `models.py` (SQLAlchemy models and relationships)
- [x] Create `repositories/payment_persona_repo.py` (Payment persona database operations)
- [x] Update `repositories/conversation_repo.py` (Support storing `payment_persona_id` on startup)
- [x] Modify `services/prompt_builder.py` (Add BEHAVIOURAL vs. PAYMENT persona prompt blocks and behavior rules)
- [x] Update `services/chat_service.py` (Accept and pass `payment_persona`)
- [x] Update `services/summary_generator.py` (Integrate behavioral and payment audit summaries)
- [x] Revise `seed.py` (Recreate and seed 10 rich customer payment personas)
- [x] Update `app.py` (Update UI to fetch, display, and pass payment personas, plus refresh database setup)
