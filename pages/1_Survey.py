import streamlit as st
from db import init_db, insert_response
from survey_config import QUESTIONS, METADATA_FIELDS, CATEGORIES

st.set_page_config(
    page_title="AI Survey — Take the Survey",
    page_icon="📋",
    layout="centered",
)

init_db()

st.title("AI in Schools — Survey Form")
st.markdown("Please answer all questions below and click **Submit** at the bottom.")

with st.form("survey_form", clear_on_submit=True):
    # --- Metadata Section ---
    st.subheader("About Your School")
    meta = {}
    for field in METADATA_FIELDS:
        if field["type"] == "text_input":
            meta[field["id"]] = st.text_input(
                field["label"],
                placeholder=field.get("placeholder", ""),
            )
        elif field["type"] == "selectbox":
            meta[field["id"]] = st.selectbox(field["label"], field["options"])

    st.divider()

    # --- Questions grouped by category ---
    answers = {}
    current_category = None

    for q in QUESTIONS:
        if q["category"] != current_category:
            current_category = q["category"]
            st.subheader(current_category)

        label = f"**Q{q['number']}.** {q['text']}"

        if q["type"] == "radio":
            answers[q["id"]] = st.radio(
                label,
                options=q["options"],
                index=None,
                key=q["id"],
            )
        elif q["type"] == "multiselect":
            max_note = ""
            if "max_selections" in q:
                max_note = f" *(select up to {q['max_selections']})*"
            answers[q["id"]] = st.multiselect(
                label + max_note,
                options=q["options"],
                key=q["id"],
            )
        elif q["type"] == "slider":
            answers[q["id"]] = st.slider(
                label,
                min_value=q["min_value"],
                max_value=q["max_value"],
                value=5,
                key=q["id"],
            )

    st.divider()
    submitted = st.form_submit_button("Submit Survey", type="primary", use_container_width=True)

if submitted:
    # Validation
    errors = []

    # Check required metadata
    if not meta.get("city", "").strip():
        errors.append("Please enter your City / State.")

    # Check all radio questions are answered
    for q in QUESTIONS:
        if q["type"] == "radio" and not answers.get(q["id"]):
            errors.append(f"Q{q['number']}: Please select an answer.")
        elif q["type"] == "multiselect" and not answers.get(q["id"]):
            errors.append(f"Q{q['number']}: Please select at least one option.")

    # Check Q9 max selections
    q9 = next(q for q in QUESTIONS if q["id"] == "q9_barriers")
    if len(answers.get("q9_barriers", [])) > q9.get("max_selections", 99):
        errors.append(f"Q{q9['number']}: Please select at most {q9['max_selections']} options.")

    if errors:
        for err in errors:
            st.error(err)
    else:
        data = {**meta, **answers}
        insert_response(data)
        st.cache_data.clear()
        st.success("Thank you! Your response has been recorded successfully.")
        st.balloons()
