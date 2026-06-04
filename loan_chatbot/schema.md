# Database Schema Documentation

This document outlines the SQL tables used by the **FinGuard HyperPersona** loan recovery system. The schema is defined with PostgreSQL‑compatible types and includes a brief description of each column and its typical value range.

---

## `customers`
| Column | Type | Description |
|--------|------|-------------|
| `customer_id` | `SERIAL PRIMARY KEY` | Auto‑incremented identifier for the customer |
| `full_name` | `VARCHAR` | Customer's full name |
| `phone_number` | `VARCHAR` | Contact phone number |
| `national_id` | `VARCHAR` | Government‑issued ID |
| `city` | `VARCHAR` | City of residence |
| `occupation` | `VARCHAR` | Current occupation |
| `preferred_language` | `VARCHAR` | Preferred language for interaction |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Record creation time |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | Last update time |

---

## `loans`
| Column | Type | Description |
|--------|------|-------------|
| `loan_id` | `SERIAL PRIMARY KEY` | Loan identifier |
| `customer_id` | `INTEGER NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE` | Owner of the loan |
| `loan_type` | `VARCHAR` | Type of loan (e.g., personal, mortgage) |
| `principal_amount` | `FLOAT` | Original loan amount |
| `pending_amount` | `FLOAT` | Amount still owed |
| `emi_amount` | `FLOAT` | Monthly installment amount |
| `emi_paid_count` | `INTEGER DEFAULT 0` | Number of EMIs paid |
| `emi_pending_count` | `INTEGER DEFAULT 0` | Number of EMIs remaining |
| `due_date` | `DATE` | Next payment due date |
| `days_past_due` | `INTEGER DEFAULT 0` | Days past the due date |
| `credit_score` | `INTEGER` | Credit score of the borrower |
| `risk_level` | `VARCHAR` | Risk categorisation (e.g., low, medium, high) |
| `call_priority` | `VARCHAR` | Priority for outbound calls |
| `payment_emi_missed_reason` | `VARCHAR` | Reason supplied for missed EMI |
| `penalty_charges` | `FLOAT DEFAULT 0.0` | Accrued penalties |
| `interest_rate` | `FLOAT` | Annual interest rate |
| `loan_start_date` | `DATE` | Date loan was issued |
| `tenure_months` | `INTEGER` | Loan term in months |
| `account_status` | `VARCHAR` | Current status (active, closed, delinquent) |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Record creation time |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | Last update time |

---

## `hyper_personas` (Behavioral Archetype)
| Column | Type | Typical Range / Values | Description |
|--------|------|------------------------|-------------|
| `hyperpersona_id` | `SERIAL PRIMARY KEY` | – | Identifier for the persona record |
| `customer_id` | `INTEGER NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE` | – | FK to the owning customer |
| `persona_name` | `VARCHAR(100)` | Any free‑form name | Human readable label |
| `payment_persona` | `VARCHAR(50)` | `"PP-01"` to `"PP-10"` | Initial payment behaviour class tag |
| `human_persona` | `VARCHAR(50)` | `"HP-01"` to `"HP-10"` | Underlying human‑like communication style tag |
| `interruption_count` | `INTEGER DEFAULT 0` | `0…∞` | Observed count of customer interruptions |
| `redirect_acceptance` | `NUMERIC(3,2) DEFAULT 1.00` | `0.00‑1.00` | Probability the user accepts a redirect |
| `communication_style` | `VARCHAR(50)` | `"Direct"`, `"Interruptive"`, `"Supportive"` | Interactive vocal pace |
| `listens_patiently` | `BOOLEAN DEFAULT TRUE` | `TRUE / FALSE` | Whether the persona listens patiently |
| `interrupts_often` | `BOOLEAN DEFAULT FALSE` | `TRUE / FALSE` | Whether the persona frequently interrupts |
| `patience_level` | `SMALLINT` | `0‑10` | Higher = more patient |
| `resistance_level` | `NUMERIC(3,2)` | `0.00‑1.00` | Higher = more resistant to suggestions |
| `emotional_tone` | `VARCHAR(30)` | `"Calm"`, `"Anxious"`, `"Angry"`, `"Neutral"` | Emotional tone used |
| `preferred_agent_style` | `VARCHAR(30)` | `"Empathetic Detailed"`, `"Concise Direct"` | Desired agent dialogue style |
| `max_agent_sentences` | `INTEGER DEFAULT 2` | `1‑5` | Max sentences per bot turn |
| `pause_frequency` | `VARCHAR(30)` | `"low"`, `"medium"`, `"high"` | Frequency of conversational breaks |
| `explanation_depth` | `VARCHAR(30)` | `"brief"`, `"detailed"` | Length/detail of explanations |
| `option_strategy` | `VARCHAR(30)` | `"one_option"`, `"multiple_options"` | Choice presentation strategy |
| `interruption_handling` | `VARCHAR(30)` | `"listen"`, `"yield"`, `"reassure"`, `"yield"` | Action when customer interrupts |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | – | Record creation time |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | – | Last update time |

---

## `payment_personas` (Strategic & Financial Archetype)
| Column | Type | Description |
|--------|------|-------------|
| `payment_persona_id` | `SERIAL PRIMARY KEY` | Auto‑incremented identifier for the payment persona |
| `customer_id` | `INTEGER NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE` | Owning customer |
| `loan_id` | `INTEGER NOT NULL REFERENCES loans(loan_id) ON DELETE CASCADE` | Associated loan |
| `persona_label` | `VARCHAR` | Tag identifying the financial profile archetype (e.g. `"PP-04 Negotiator"`) |
| `ability_to_pay` | `FLOAT DEFAULT 0.5` | Estimated capacity of repayment, scaled `0.0` to `1.0` |
| `current_income` | `FLOAT` | Customer's documented monthly income |
| `income_growth_percent` | `FLOAT` | Year-over-year income growth percentage |
| `current_loan_interest_rate` | `FLOAT` | Interest rate of the borrower's active loan |
| `eligible_new_loan_interest_rate` | `FLOAT` | Rate they qualify for if they restructure or take a new loan |
| `refinance_eligible` | `BOOLEAN DEFAULT FALSE` | Flag denoting if the current rate is higher than the eligible new rate |
| `estimated_monthly_saving` | `FLOAT DEFAULT 0.0` | Estimated monthly savings if they choose to refinance |
| `payment_barrier` | `VARCHAR` | Captured structural financial barrier (e.g. `"salary_delay"`, `"working_capital_delay"`) |
| `negotiation_style` | `VARCHAR` | Negotiation manner of the borrower (e.g. `"Collaborative"`, `"Factual"`) |
| `preferred_resolution` | `VARCHAR` | Resolution strategy preferred by customer (e.g. `"refinance"`, `"extension"`) |
| `recommended_agent_strategy` | `VARCHAR` | Core strategy displayed on agent portal (e.g. `"Lower Rate Offer"`, `"Grace Period Offer"`) |
| `agent_instruction` | `VARCHAR` | Core strategic instruction overriding system prompt parameters |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Record creation time |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | Last update time |

---

## `conversations`
| Column | Type | Description |
|--------|------|-------------|
| `conversation_id` | `SERIAL PRIMARY KEY` | Unique ID |
| `customer_id` | `INTEGER NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE` | Linked customer |
| `loan_id` | `INTEGER NOT NULL REFERENCES loans(loan_id) ON DELETE CASCADE` | Associated loan |
| `hyperpersona_id` | `INTEGER NOT NULL REFERENCES hyper_personas(hyperpersona_id) ON DELETE CASCADE` | Behavioral persona used |
| `payment_persona_id` | `INTEGER REFERENCES payment_personas(payment_persona_id) ON DELETE SET NULL` | Linked strategic payment persona used |
| `status` | `VARCHAR DEFAULT 'IN_PROGRESS'` | `IN_PROGRESS` or `COMPLETED` |
| `started_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | When the conversation began |
| `ended_at` | `TIMESTAMP` | When it finished |
| `summary` | `VARCHAR` | LLM‑generated summary |
| `payment_intent` | `VARCHAR` | `promised`, `refused`, `partial`, `escalate`, `unknown` |
| `promised_payment_date` | `DATE` | Date user promises to pay |
| `promised_amount` | `FLOAT` | Amount promised |
| `missed_emi_reason` | `VARCHAR` | Reason for missed EMI, if any |
| `next_action` | `VARCHAR` | Suggested next step for the agent |
| `current_stage` | `VARCHAR DEFAULT 'STAGE 1 — GREETING'` | State‑machine stage |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Record creation time |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | Last update time |

---

## `messages`
| Column | Type | Description |
|--------|------|-------------|
| `message_id` | `SERIAL PRIMARY KEY` | Message identifier |
| `conversation_id` | `INTEGER NOT NULL REFERENCES conversations(conversation_id) ON DELETE CASCADE` | Parent conversation |
| `sender` | `VARCHAR` | `customer` or `agent` |
| `message_text` | `VARCHAR NOT NULL` | Text content |
| `detected_intent` | `VARCHAR` | Intent detected by LLM |
| `sentiment` | `VARCHAR` | Sentiment label (positive/negative/neutral) |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Timestamp |

---

## `payment_commitments`
| Column | Type | Description |
|--------|------|-------------|
| `commitment_id` | `SERIAL PRIMARY KEY` | Commitment identifier |
| `customer_id` | `INTEGER NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE` | Customer making the promise |
| `loan_id` | `INTEGER NOT NULL REFERENCES loans(loan_id) ON DELETE CASCADE` | Related loan |
| `conversation_id` | `INTEGER NOT NULL REFERENCES conversations(conversation_id) ON DELETE CASCADE` | Conversation where promise was made |
| `promised_amount` | `FLOAT` | Amount promised |
| `promised_date` | `DATE` | Date promised for payment |
| `commitment_status` | `VARCHAR DEFAULT 'ACTIVE'` | `ACTIVE`, `MET`, `BROKEN` |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Record creation time |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | Last update time |

---

**Notes**
- All `*_at` timestamps use UTC by default.
- Cascading deletes ensure that removing a `customer` also removes related loans, behavioral hyper-personas, payment personas, conversations, messages, and payment commitments.
- The `hyper_personas` columns such as `patience_level` and `resistance_level` are updated by the system using an exponential moving average (`new_val = old * 0.7 + observed * 0.3`).
- The `payment_personas` are used to drive strategic financial solutions like refinancing pitches or hardship waivers based on ability to pay and rate differences.

This file is located at the project root (`/Users/papince/Downloads/Hyperpersona/loan_chatbot/schema.md`) for quick reference by developers and data engineers.
