# HyperPersona Table Values for Sample Customers

This document provides concrete example rows for the **`hyper_personas`** table for two sample customers – **Papince** and **Abhay**. Each column entry includes a comment describing the stored value and enumerates the permissible options for that column.

---

## Columns Overview
| Column | Type | Typical Range / Values |
|--------|------|------------------------|
| `hyperpersona_id` | `SERIAL PRIMARY KEY` | Auto‑generated identifier |
| `customer_id` | `INTEGER NOT NULL` | FK to `customers` |
| `persona_name` | `VARCHAR(100)` | Free‑form name |
| `payment_persona` | `VARCHAR(50)` | `"strict"`, `"lenient"`, `"neutral"` |
| `human_persona` | `VARCHAR(50)` | `"cautious"`, `"aggressive"` |
| `interruption_count` | `INTEGER DEFAULT 0` | `0…∞` |
| `redirect_acceptance` | `NUMERIC(3,2) DEFAULT 1.00` | `0.00‑1.00` |
| `communication_style` | `VARCHAR(50)` | `"formal"`, `"casual"` |
| `listens_patiently` | `BOOLEAN DEFAULT TRUE` | `TRUE / FALSE` |
| `interrupts_often` | `BOOLEAN DEFAULT FALSE` | `TRUE / FALSE` |
| `patience_level` | `SMALLINT` | `0‑10` |
| `resistance_level` | `NUMERIC(3,2)` | `0.00‑1.00` |
| `emotional_tone` | `VARCHAR(30)` | `"neutral"`, `"empathetic"`, `"firm"` |
| `preferred_agent_style` | `VARCHAR(30)` | `"coach"`, `"coach‑strict"` |
| `max_agent_sentences` | `INTEGER DEFAULT 2` | `1‑5` |
| `pause_frequency` | `VARCHAR(30)` | `"low"`, `"medium"`, `"high"` |
| `explanation_depth` | `VARCHAR(30)` | `"brief"`, `"detailed"` |
| `option_strategy` | `VARCHAR(30)` | `"single‑choice"`, `"multiple‑choice"` |
| `interruption_handling` | `VARCHAR(30)` | `"soft"`, `"firm"` |
| `created_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` | Auto timestamp |
| `updated_at` | `TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP` | Auto timestamp |

---

## Sample Data Rows

### 1️⃣ Papince
| Column | Value | Comment / Options |
|--------|-------|-------------------|
| `hyperpersona_id` | `1` | Auto‑generated primary key |
| `customer_id` | `1` | FK to `customers` (Papince) |
| `persona_name` | `Papince Persona` | Free‑form label |
| `payment_persona` | `strict` | Options: `strict`, `lenient`, `neutral` |
| `human_persona` | `cautious` | Options: `cautious`, `aggressive` |
| `interruption_count` | `2` | Count of interruptions (≥0) |
| `redirect_acceptance` | `0.85` | Range 0.00‑1.00 – probability of accepting a redirect |
| `communication_style` | `formal` | Options: `formal`, `casual` |
| `listens_patiently` | `TRUE` | Boolean – shows patience |
| `interrupts_often` | `FALSE` | Boolean – rarely interrupts |
| `patience_level` | `8` | Scale 0‑10 (higher = more patient) |
| `resistance_level` | `0.20` | Range 0.00‑1.00 (higher = more resistant) |
| `emotional_tone` | `empathetic` | Options: `neutral`, `empathetic`, `firm` |
| `preferred_agent_style` | `coach` | Options: `coach`, `coach‑strict` |
| `max_agent_sentences` | `2` | Allowed 1‑5 sentences per bot turn |
| `pause_frequency` | `medium` | Options: `low`, `medium`, `high` |
| `explanation_depth` | `detailed` | Options: `brief`, `detailed` |
| `option_strategy` | `single-choice` | Options: `single‑choice`, `multiple‑choice` |
| `interruption_handling` | `soft` | Options: `soft`, `firm` |
| `created_at` | `2026-01-15 09:12:34 UTC` | Auto timestamp (record creation) |
| `updated_at` | `2026-05-30 14:45:02 UTC` | Auto timestamp (last update) |

---

### 2️⃣ Abhay
| Column | Value | Comment / Options |
|--------|-------|-------------------|
| `hyperpersona_id` | `2` | Auto‑generated primary key |
| `customer_id` | `2` | FK to `customers` (Abhay) |
| `persona_name` | `Abhay Persona` | Free‑form label |
| `payment_persona` | `lenient` | Options: `strict`, `lenient`, `neutral` |
| `human_persona` | `aggressive` | Options: `cautious`, `aggressive` |
| `interruption_count` | `5` | Count of interruptions (≥0) |
| `redirect_acceptance` | `0.60` | Range 0.00‑1.00 |
| `communication_style` | `casual` | Options: `formal`, `casual` |
| `listens_patiently` | `FALSE` | Boolean – does not listen patiently |
| `interrupts_often` | `TRUE` | Boolean – frequently interrupts |
| `patience_level` | `4` | Scale 0‑10 |
| `resistance_level` | `0.65` | Range 0.00‑1.00 |
| `emotional_tone` | `firm` | Options: `neutral`, `empathetic`, `firm` |
| `preferred_agent_style` | `coach‑strict` | Options: `coach`, `coach‑strict` |
| `max_agent_sentences` | `3` | Allowed 1‑5 sentences per bot turn |
| `pause_frequency` | `high` | Options: `low`, `medium`, `high` |
| `explanation_depth` | `brief` | Options: `brief`, `detailed` |
| `option_strategy` | `multiple-choice` | Options: `single‑choice`, `multiple‑choice` |
| `interruption_handling` | `firm` | Options: `soft`, `firm` |
| `created_at` | `2026-02-03 11:07:12 UTC` | Auto timestamp (record creation) |
| `updated_at` | `2026-05-28 09:20:45 UTC` | Auto timestamp (last update) |

---

**Note**: These rows are illustrative examples that conform to the column definitions and typical value ranges defined in `schema.md`. In a production system the actual values would be populated dynamically by the HyperPersona engine based on observed user interactions.
