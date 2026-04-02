from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from agent import BacklogAgent, analysis_to_dataframe, save_outputs


load_dotenv()

st.set_page_config(page_title="Agentic AI Backlog Planner", layout="wide")

st.title("Agentic AI Backlog Planner")
st.caption("Lightweight thesis MVP for backlog prioritization, assignment suggestions, and sprint summaries.")

base_dir = Path(__file__).resolve().parent
sample_path = base_dir / "backlog_sample.csv"

with st.sidebar:
    st.header("Configuration")
    model_name = st.selectbox(
        "Model",
        options=["gpt-5.4-mini", "gpt-5.4"],
        index=0,
        help="Use gpt-5.4-mini for lower cost and faster responses, or gpt-5.4 for stronger reasoning.",
    )
    project_name = st.text_input("Project name", value="Software Project Management Thesis Demo")
    uploaded_file = st.file_uploader("Upload backlog CSV", type=["csv"])

if uploaded_file is not None:
    backlog_df = pd.read_csv(uploaded_file)
else:
    backlog_df = pd.read_csv(sample_path)

st.subheader("Input backlog")
st.dataframe(backlog_df, use_container_width=True)

run_button = st.button("Run agent", type="primary")

if run_button:
    try:
        agent = BacklogAgent(model=model_name)
        backlog_csv_text = backlog_df.to_csv(index=False)
        analysis = agent.analyze_backlog_text(backlog_csv_text, project_name=project_name)
        results_df = analysis_to_dataframe(analysis)
        json_path, csv_path = save_outputs(analysis, base_dir / "results")

        st.success("Analysis completed successfully.")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("Recommended task plan")
            st.dataframe(results_df, use_container_width=True)

        with col2:
            st.subheader("Sprint goal")
            st.write(analysis.recommended_sprint_goal)
            st.subheader("Sprint summary")
            st.write(analysis.sprint_plan.summary)
            st.subheader("Top priorities")
            for item in analysis.sprint_plan.top_priorities:
                st.write(f"- {item}")
            st.subheader("Major blockers")
            for item in analysis.sprint_plan.major_blockers:
                st.write(f"- {item}")
            st.subheader("Major risks")
            for item in analysis.sprint_plan.major_risks:
                st.write(f"- {item}")

        st.subheader("Download outputs")
        st.download_button(
            label="Download analysis CSV",
            data=csv_path.read_bytes(),
            file_name="backlog_analysis.csv",
            mime="text/csv",
        )
        st.download_button(
            label="Download analysis JSON",
            data=json_path.read_bytes(),
            file_name="backlog_analysis.json",
            mime="application/json",
        )

    except Exception as exc:
        st.error(f"Error: {exc}")
        st.exception(exc)
