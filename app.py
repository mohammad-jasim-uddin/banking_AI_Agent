from __future__ import annotations

import pandas as pd
import streamlit as st

from core.router import route_message
from database.db import fetch_logs, fetch_tickets, init_db, seed_demo_data
from evaluation.evaluator import run_classification_evaluation


init_db()
seed_demo_data()

st.set_page_config(
    page_title="Banking Customer Support AI Agent",
    page_icon="🏦",
    layout="wide",
)

st.title("🏦 Banking Customer Support AI Agent")
st.caption("Multi-agent customer support simulation with classification, ticketing, query handling, logs, and evaluation")

with st.sidebar:
    st.header("How to test")
    st.markdown(
        """
        Try messages such as:
        - `Thanks for resolving my credit card issue.`
        - `My debit card replacement still hasn’t arrived.`
        - `Could you check the status of ticket 650932?`
        """
    )


tab1, tab2, tab3, tab4 = st.tabs(["Agent Simulation", "Support Tickets", "Logs", "Evaluation"])

with tab1:
    st.subheader("Simulate agent routing")
    user_message = st.text_area(
        "Enter customer message",
        placeholder="Example: Could you check the status of ticket 650932?",
        height=140,
    )

    col1, col2 = st.columns([1, 4])
    with col1:
        process = st.button("Process Message", use_container_width=True)

    if process:
        if not user_message.strip():
            st.warning("Please enter a message before processing.")
        else:
            result = route_message(user_message)
            st.success("Message processed successfully")

            c1, c2, c3 = st.columns(3)
            c1.metric("Classification", result["classification"])
            c2.metric("Routed Agent", result["agent"])
            c3.metric("Ticket Number", str(result["ticket_number"]) if result["ticket_number"] else "N/A")

            st.markdown("### Response")
            st.info(result["response"])

with tab2:
    st.subheader("Support ticket database")
    tickets = fetch_tickets()
    if tickets:
        df_tickets = pd.DataFrame(
            tickets,
            columns=["Ticket Number", "Customer Name", "Issue Text", "Status", "Created At"],
        )
        st.dataframe(df_tickets, use_container_width=True)
    else:
        st.info("No support tickets found.")

with tab3:
    st.subheader("System logs")
    logs = fetch_logs()
    if logs:
        df_logs = pd.DataFrame(
            logs,
            columns=["ID", "User Message", "Classification", "Routed Agent", "Response", "Ticket Number", "Success", "Created At"],
        )
        st.dataframe(df_logs, use_container_width=True)
    else:
        st.info("No logs available yet.")

with tab4:
    st.subheader("Classification evaluation")
    accuracy, results = run_classification_evaluation()
    st.metric("Accuracy", f"{accuracy * 100:.2f}%")
    st.dataframe(pd.DataFrame(results), use_container_width=True)
