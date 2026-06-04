# Skills & Cognitive Templates Layer 💡

This directory houses the structured definition of cognitive agent behaviors, skill files, and model prompt configurations that guide the chatbot's decision-making strategies.

## 📂 Contents & Descriptions

### `skills/hyperpersona-conversation-planner/`
This folder implements the **Hyperpersona Conversation Planner** skill, which defines how the chatbot analyzes conversation state and generates strategic advisor guidance.

1. **`SKILL.md`**
   * **Purpose**: The master skill specification outlining how a strategic agent planner should think, act, and reason during a debt-recovery call.
   * **Core Methodology**: It defines a 5-step analytical checklist:
     1. **Identify the Persona Match**: Match the current conversation with the target customer's dual-persona: the behavioral hyper-persona and the strategic payment persona.
     2. **Assess the Current Stage**: Track progress from GREETING down to COMMITMENT or TRANSFER.
     3. **Review Conversation Rules**: Evaluate behavioral rules (such as sentence-count budgets, interrupter patterns, and emotional preferences) and strategic financial guidelines (refinancing terms or extension parameters).
     4. **Formulate Next-Step Goal**: Plan the immediate conversational milestone (e.g., pitching a rate drop vs. offering a grace period).
     5. **Suggest Co-Pilot Reply**: Propose a high-quality, compliant response that adheres strictly to the persona's traits and numerical facts.

2. **`agents/openai.yaml`**
   * **Purpose**: Structured model configuration parameters and prompt instructions for LLMs (like OpenAI or Gemini) to execute the planner skill.
   * **Key Features**: Directs the LLM on how to parse the live chat history and output the advice using structured Markdown sections (matching the format in `SKILL.md` and the rule-based service fallback).
