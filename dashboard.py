import streamlit as st
import pandas as pd
from datetime import datetime
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history

if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False


# welcome section

if not st.session_state.tracker_started:
    st.title("Welcome to AI Water Intake Tracker")
    st.markdown("""
                Track your daily hydration with help of AI Assistant.
                Log your intake, get smart feedback abd stay healthy effortlessly!
                """)
    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.rerun()

else:
    st.title("AI Water Intake Tracker")
    user_id = "user_123"  # In real app, this would come from auth system

    intake_ml = st.number_input("Enter water intake (ml)", min_value=0, step=50)

    if st.button("Log Intake"):
        log_intake(user_id, intake_ml)
        agent = WaterIntakeAgent()
        feedback = agent.analyze_intake(intake_ml)
        st.success(f"Intake logged! AI Feedback: {feedback}")

    st.subheader("Your Intake History")
    history = get_intake_history(user_id)
    if history:
        df = pd.DataFrame(history, columns=["Intake (ml)", "Date"])
        st.table(df)
    else:
        st.info("No intake history found. Start logging your water intake!")
