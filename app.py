import streamlit as st
from db import init_db, get_response_count

st.set_page_config(
    page_title="AI in Schools Survey",
    page_icon="🎓",
    layout="centered",
)

# Initialize database on first run
init_db()

st.title("AI in Schools Survey")
st.subheader("Gauging Artificial Intelligence Adoption in Indian Private Schools")

st.markdown(
    """
    Welcome! This survey is designed to understand how private schools in India
    are currently using — or planning to use — Artificial Intelligence across
    teaching, administration, and student engagement.

    **Who should take this survey?**
    School principals, directors, and academic heads of private schools.

    **How long does it take?**
    About 3–5 minutes (10 questions).
    """
)

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.metric("Total Responses Collected", get_response_count())
with col2:
    st.metric("Survey Questions", 10)

st.divider()

st.markdown(
    """
    ### How to Navigate

    Use the **sidebar** on the left to access:

    - **Survey** — Fill out the questionnaire
    - **Dashboard** — View analytics and download responses
    """
)
