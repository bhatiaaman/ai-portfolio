"""Streamlit UI for the Status Reporter — enforces a human-review step.

Run:  streamlit run app.py
"""
import streamlit as st

from report import draft_status

st.title("Weekly Status Report — AI draft + human review")

notes = st.text_area("Standup notes", height=160,
                     placeholder="Paste this week's standup notes...")
csv_file = st.file_uploader("Jira CSV export", type="csv")

if st.button("Generate draft") and notes and csv_file:
    # Persist the upload so report.py can read it by path
    with open("_upload.csv", "wb") as f:
        f.write(csv_file.getbuffer())
    with st.spinner("Drafting..."):
        st.session_state["draft"] = draft_status(notes, "_upload.csv")

if "draft" in st.session_state:
    st.subheader("Review & edit before sending")
    # The human-in-the-loop checkpoint: editable, nothing auto-sends.
    edited = st.text_area("Draft", value=st.session_state["draft"], height=360)
    if st.button("Approve & copy"):
        st.success("Approved. Copy the text above into your report tool.")
        st.code(edited)
