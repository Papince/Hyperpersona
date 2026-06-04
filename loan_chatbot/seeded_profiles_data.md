# Seeded Database Profiles: Papince vs. Abhay

This document displays the exact database records populated for **Papince** and **Abhay** in the SQLite database (`loan_chatbot.db`) by [seed.py](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/seed.py).

---

## 1. `customers` Table

| Column Name | Papince (ID: 1) | Abhay (ID: 2) |
| :--- | :--- | :--- |
| `customer_id` | `1` | `2` |
| `full_name` | `Papince` | `Abhay` |
| `phone_number` | `7011019759` | `9876543211` |
| `national_id` | `XXXX-XXXX-1111` | `XXXX-XXXX-2222` |
| `city` | `Delhi` | `Mumbai` |
| `occupation` | `Business Owner` | `Software Consultant` |
| `preferred_language` | `English` | `English` |

---

## 2. `loans` Table

| Column Name | Papince (ID: 1) | Abhay (ID: 2) | Note |
| :--- | :--- | :--- | :--- |
| `loan_id` | `1` | `2` | Auto-increment PK |
| `customer_id` | `1` | `2` | FK to `customers.customer_id` |
| `loan_type` | `Personal Loan` | `Personal Loan` | Common loan product |
| `principal_amount` | `Rs. 300,000.0` | `Rs. 300,000.0` | Principal sanctioned |
| `pending_amount` | `Rs. 45,000.0` | `Rs. 45,000.0` | Total delinquent EMIs |
| `emi_amount` | `Rs. 7,500.0` | `Rs. 7,500.0` | Monthly payment due |
| `emi_paid_count` | `15` | `15` | Fully cleared cycles |
| `emi_pending_count` | `5` | `5` | Missed/unpaid cycles |
| `due_date` | `2026-05-15` | `2026-05-15` | Date of last missed payment |
| `days_past_due` | `19` | `19` | Days late from due date |
| `credit_score` | `680` | `680` | Moderate bureau score |
| `risk_level` | `Medium` | `Medium` | Recovery priority score |
| `call_priority` | `High` | `High` | Queue priority status |
| `payment_emi_missed_reason` | `Not captured yet` | `Not captured yet` | Dynamic extraction field |
| `penalty_charges` | `Rs. 500.0` | `Rs. 500.0` | Late fee accumulated |
| `interest_rate` | **`12.0%`** | **`10.0%`** | **Abhay's rate is 10% (lower than new)** |
| `loan_start_date` | `2025-02-15` | `2025-02-15` | Cycle start date |
| `tenure_months` | `20` | `20` | Full contract term |
| `account_status` | `Overdue` | `Overdue` | Delinquent indicator |

---

## 3. `hyper_personas` Table (Behavioral)

| Column Name | Papince (ID: 1) | Abhay (ID: 2) | Description / Impact |
| :--- | :--- | :--- | :--- |
| `hyperpersona_id` | `1` | `2` | Primary key |
| `customer_id` | `1` | `2` | FK to `customers.customer_id` |
| `persona_name` | `Papince (Cooperative Negotiator)` | `Abhay (Defensive Interrupter)` | Behavioral profile label |
| `payment_persona` | `PP-04 Negotiator` | `PP-04 Negotiator` | Initial payment behavior class |
| `human_persona` | `HP-09 Cooperative Listener` | `HP-10 Interruptive Listener` | Communication archetype class |
| `interruption_count` | `0` | `6` | Observed historical interruptions |
| `redirect_acceptance` | `0.92` | `0.90` | Likelihood to yield to topics |
| `communication_style` | `Direct` | `Interruptive` | Interactive vocal pace |
| `listens_patiently` | `True` | `False` | Does customer let agent finish? |
| `interrupts_often` | `False` | `True` | Frequent conversational over-talking |
| `patience_level` | **`9 / 10`** | **`3 / 10`** | **Low patience (Abhay) forces 1-sentence answers** |
| `resistance_level` | `0.70` | `0.70` | Initial repayment resistance factor |
| `emotional_tone` | `Calm` | `Calm` | Current vocal emotion standard |
| `preferred_agent_style`| `Empathetic Detailed` | `Concise Direct` | Ideal agent vocal approach |
| `max_agent_sentences` | **`3`** | **`1`** | **Strict agent sentence limits per turn** |
| `pause_frequency` | `low` | `high` | Frequency of conversational breaks |
| `explanation_depth` | `detailed` | `brief` | Depth of response details expected |
| `option_strategy` | `multiple_options` | `one_option` | Choice strategy preferred |
| `interruption_handling`| `listen` | `yield` | Action when customer interrupts |

---

## 4. `payment_personas` Table (Strategic / Financial)

| Column Name | Papince (ID: 1) | Abhay (ID: 2) | Direct Strategic Consequence |
| :--- | :--- | :--- | :--- |
| `payment_persona_id` | `1` | `2` | Primary key |
| `customer_id` | `1` | `2` | FK to `customers` table |
| `loan_id` | `1` | `2` | FK to `loans` table |
| `persona_label` | `PP-04 Negotiator` | `PP-04 Negotiator` | Structural payment category tag |
| `ability_to_pay` | `0.75` | `0.90` | Repayment feasibility rating (0.0 to 1.0) |
| `current_income` | `Rs. 150,000.0` | `Rs. 200,000.0` | Verified monthly income |
| `income_growth_percent`| `15.0%` | `25.0%` | Year-over-year growth trajectory |
| `current_loan_interest_rate` | **`12.0%`** | **`10.0%`** | **Abhay's rate is better than eligible refinance** |
| `eligible_new_loan_interest_rate`| **`10.5%`** | **`12.5%`** | **Papince qualifies for rate reduction** |
| `refinance_eligible` | **`True`** | **`False`** | **Abhay is ineligible because refinance rate is higher** |
| `estimated_monthly_saving`| `Rs. 1,200.0` | `Rs. 0.0` | Savings from refinance rate difference |
| `payment_barrier` | `working_capital_delay` | `salary_delay` | Extracted core reason for non-payment |
| `negotiation_style` | `Collaborative` | `Factual` | Interactive negotiation tone |
| `preferred_resolution` | `refinance` | `extension` | Ideal financial final resolution |
| `recommended_agent_strategy`| `Lower Rate Offer` | `Grace Period Offer` | Highlight strategy on counselor dashboard |
| `agent_instruction` | **"Offer a lower interest rate of 10.5% to save Rs. 1,200 per month."** | **"Do NOT offer refinance as the new eligible rate (12.5%) is higher than his current rate (10.0%). Instead, offer a 7-day grace period extension without penalties due to his salary delay."** | **Direct core prompt instruction overriding the strategy module** |
