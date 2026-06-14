# banking_AI_Agent
Banking Customer Support AI Agent
# Banking Customer Support AI Agent

A professional multi-agent banking support assistant built with Python, Streamlit, SQLite, and optional LangGraph orchestration.

## Features

- Classifies customer messages into:
  - Positive Feedback
  - Negative Feedback
  - Query
- Generates personalized thank-you responses
- Creates new 6-digit complaint tickets for negative feedback
- Checks ticket status for ticket-related queries
- Stores support tickets in SQLite
- Maintains interaction logs for monitoring and debugging
- Includes a Streamlit dashboard for simulation, evaluation, and operational visibility
- Ships with sample evaluation cases and seeded demo tickets

## Project Structure

```text
banking_ai_agent/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── agents/
│   ├── __init__.py
│   ├── classifier_agent.py
│   ├── feedback_agent.py
│   └── query_agent.py
├── core/
│   ├── __init__.py
│   ├── prompts.py
│   ├── router.py
│   ├── state_graph.py
│   └── utils.py
├── database/
│   ├── __init__.py
│   ├── db.py
│   └── schema.py
├── evaluation/
│   ├── __init__.py
│   ├── evaluator.py
│   └── test_cases.py
├── logs/
│   └── .gitkeep
└── data/
```

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
2. Activate it:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Sample Inputs

- `Thanks for resolving my credit card issue.`
- `My debit card replacement still hasn’t arrived.`
- `Could you check the status of ticket 650932?`
- `I appreciate your quick support on my account issue.`
- `My mobile banking app still fails during login.`

## Notes

- This project uses a robust rules-first classifier so it runs immediately without paid APIs.
- You can later upgrade response generation using OpenAI or Azure OpenAI.
- The database is created automatically on first launch.
- Demo tickets are seeded automatically if the table is empty.

## Suggested Future Enhancements

- LLM-based classification refinement
- Sentiment score visualization
- Admin analytics dashboard
- Human-in-the-loop ticket escalation
- Customer profile memory
- CSV export for logs and reports
- Unit tests and CI/CD integration
