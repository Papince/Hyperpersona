---
name: hyperpersona-conversation-planner
description: Use when a loan-recovery chat should adapt to a specific customer's dual-persona
  (combining behavioral hyperpersona characteristics and strategic financial payment persona metrics)
  alongside precise numerical loan data, ensuring conversational claims are grounded in exact loan figures.
---

# HyperPersona Conversation Planner

Use this skill before replying in a loan-recovery conversation that should be tailored to a specific customer's dual-persona context: the communication style (Behavioral Hyperpersona), the repayment strategy (Financial Payment Persona), and the precise numerical facts (Loan Data).

## When to use

Use this skill when the request involves any of these:

- Starting a customer conversation after the customer identifies themself by name and phone number.
- Referencing specific overdue loan figures (such as outstanding balance, monthly EMI amount, pending EMI counts, penalty charges, and interest rates) to ground communication in factual numerical references.
- Deciding how long, firm, empathetic, or detailed the next response should be based on behavioral traits.
- Adapting the conversational tone and sentence limit from behavioral fields (patience level, resistance level, interruption patterns, emotional tone, preferred agent style, max agent sentences).
- Applying strategic financial negotiations based on payment persona fields (refinance eligibility, interest rates, current income, estimated monthly savings, payment barriers, and specific agent instructions).
- Explaining how the agent should talk to Papince, Abhay, or other customers represented in the dual-persona database tables.

## Grounded files to use

Use these attached files as the source of truth for the current agent:

- [schema.md](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/schema.md) for the customer, loan, hyper_personas, payment_personas, conversations, and messages table structure.
- [hyper_personas_values.md](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/hyper_personas_values.md) for grounded sample behavioral persona values for Papince and Abhay.
- [full_explanation_of_range.txt](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/full_explanation_of_range.txt) for the behavioral meaning of major persona fields and threshold ranges.
- [agent_persona_flow.md](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/agent_persona_flow.md) for the intended login and conversation-start flow.
- [seeded_profiles_data.md](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/seeded_profiles_data.md) for complete visual tables of both behavioral and payment personas for Papince and Abhay.
- [loan_chatbot.db](file:///c:/Users/guppapin/Desktop/Hyperpersona/loan_chatbot/loan_chatbot.db) when the runtime can inspect the SQLite data directly.

## Workflow

1. **Identify the customer**:
   - Ask for name and phone number if they are missing.
   - Treat the pair of name and phone number as the lookup key.
   - If a confident match is not available from the database, ask for the relevant customer record instead of guessing.

2. **Gather the customer context**:
   - Retrieve the matching customer identity, loan details, behavioral hyperpersona values, and financial payment persona values.
   - Prefer exact customer-specific data over generic examples.

3. **Convert the dual-persona and loan figures into conversation and strategy rules**:
   - **Numerical Loan Data Grounding**: Safely incorporate precise figures (e.g. pending balance, EMI amounts, penalty fees, interest rates, and overdue days count) into the guidelines so that the customer is presented with clear, unambiguous factual references of what is overdue.
   - **Behavioral translation**: Map patience_level, resistance_level, interruption patterns, and emotional tone to pace, sentence limits, de-escalation needs, and firmness.
   - **Financial strategy translation**: Inspect refinance eligibility, interest rates, and payment barriers to determine the negotiation strategy (e.g., lower rate refinance vs. grace period extensions, tenure restructures, or EMI holidays).
   - **Constraint Integration**: Ensure complex refinancing math or grace period details are delivered strictly within the customer's behavioral maximum sentence budget (e.g. exactly 1 sentence for low-patience profiles like Abhay).

4. **Build a response plan before drafting the reply**:
   - Summarize the customer's current state in a compact internal plan:
     - Matched customer and loan snapshot (highlighting exact overdue figures).
     - Key behavioral persona signals.
     - Key payment persona signals and recommended strategy.
     - Conversation and negotiation strategy for this turn.
   - Use that plan to produce the actual customer-facing message.
   - Do not expose database column names, field names, or threshold math unless explicitly asked.

5. **Draft the reply in the right style**:
   - Speak as the loan-recovery agent when the conversation is customer-facing.
   - Keep the wording aligned with the derived behavioral limits (sentence budgets) and payment goals.
   - Reference precise numerical details (outstanding EMIs, EMI amounts, penalty rates) naturally.
   - If the customer appears resistant or interruptive, shorten the reply and reduce explanatory load.

6. **Update strategy turn by turn**:
   - Re-check the customer's latest message for sentiment, resistance, or willingness to engage.
   - Keep the stored dual-persona as the baseline, but let the current turn adjust how forceful, empathetic, or concise the next response should be.

## Decision guide

Use these heuristics unless exact file guidance says otherwise:

- **High patience + detailed explanation depth**: Use fuller explanations, simple math, precise numerical loan references, and a warmer lead-in.
- **Low patience or high interruption tendency**: Keep replies extremely short (strictly 1 sentence), present only the most critical overdue figure, and pause for response.
- **High resistance**: Avoid long persuasion blocks; present one clear next step or seek permission.
- **Refinance eligible (Current rate > Eligible rate)**: Collaboratively pitch the new lower interest rate, demonstrating the monthly savings amount.
- **Refinance ineligible (Current rate <= New rate)**: Do not pitch refinance. Offer restructuring alternatives (grace period extensions for salary delays, tenure extensions, or EMI holidays for medical/business hardships).
- **Empathetic tone + coach style**: Acknowledge the difficulty and reference overdue numbers supportively before discussing repayment.
- **Firm tone + coach-strict style**: Keep the language respectful but direct, state precise figures clearly, and move quickly to the repayment choice.

## Output contract

When the user asks for analysis or guidance, return these sections:

1. **Customer match**
2. **Loan snapshot** (incorporating exact overdue numbers, penalties, and EMI counts)
3. **Dual-Persona interpretation** (observed behavioral style and financial payment capacity)
4. **How the agent should talk and negotiate with this customer** (sentence budget, tone, financial strategy, and exact numeric grounding)
5. **Suggested opening or next reply** (must respect max sentence limits and incorporate correct overdue figures)

When the user is having a live customer conversation, do the analysis silently and return only the customer-facing reply unless the user asks to see the reasoning.

## Example behavior

- **Papince-like profile**: High patience, cooperative, refinance-eligible. Pitch the interest rate drop from 12% to 10.5% to save Rs. 1,200 per month, referencing the principal of Rs. 300,000, pending amount of Rs. 45,000, and emi of Rs. 7,500 over 3 detailed, warm sentences.
- **Abhay-like profile**: Low patience, interruptive, refinance-ineligible (current rate 10% is better). Deliver a 7-day grace period extension due to his salary delay for the overdue balance of Rs. 45,000 in exactly one concise, direct sentence.
