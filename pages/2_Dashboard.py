import io
import json

import pandas as pd
import plotly.express as px
import streamlit as st

from db import init_db, get_all_responses
from survey_config import QUESTIONS, COLUMN_LABELS

st.set_page_config(
    page_title="AI Survey — Dashboard",
    page_icon="📊",
    layout="wide",
)

init_db()

st.title("AI in Schools — Response Dashboard")

df = get_all_responses()

if df.empty:
    st.info("No responses yet. Share the survey to start collecting data!")
    st.stop()

# ── Helper functions ──────────────────────────────────────────────────────────

def get_question(qid: str) -> dict:
    return next(q for q in QUESTIONS if q["id"] == qid)


def plot_single_select(qid: str):
    """Bar chart for a single-select (radio) question."""
    q = get_question(qid)
    counts = df[qid].value_counts().reindex(q["options"], fill_value=0)
    fig = px.bar(
        x=counts.values,
        y=counts.index,
        orientation="h",
        labels={"x": "Responses", "y": ""},
        title=f"Q{q['number']}. {q['text'][:90]}",
        color_discrete_sequence=["#FF4B4B"],
    )
    fig.update_layout(yaxis=dict(autorange="reversed"), height=300, margin=dict(l=20, r=20, t=40, b=20))
    return fig


def plot_multiselect(qid: str):
    """Horizontal bar chart for a multiselect question (exploded counts)."""
    q = get_question(qid)
    parsed = df[qid].apply(json.loads)
    exploded = parsed.explode().dropna()
    counts = exploded.value_counts().reindex(q["options"], fill_value=0)
    fig = px.bar(
        x=counts.values,
        y=counts.index,
        orientation="h",
        labels={"x": "Times Selected", "y": ""},
        title=f"Q{q['number']}. {q['text'][:90]}",
        color_discrete_sequence=["#636EFA"],
    )
    fig.update_layout(yaxis=dict(autorange="reversed"), height=350, margin=dict(l=20, r=20, t=40, b=20))
    return fig


# ── Top Metrics ───────────────────────────────────────────────────────────────

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Responses", len(df))
with col2:
    most_common_adoption = df["q2_adoption_level"].mode().iloc[0] if not df["q2_adoption_level"].empty else "N/A"
    # Shorten for display
    short = most_common_adoption.split("—")[0].strip() if "—" in most_common_adoption else most_common_adoption
    st.metric("Most Common Adoption Level", short)
with col3:
    avg_importance = df["q8_personalization_importance"].mean()
    st.metric("Avg. Personalization Importance", f"{avg_importance:.1f} / 10")

st.divider()

# ── Category A: Awareness & Adoption ─────────────────────────────────────────

st.subheader("Awareness & Adoption")
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_single_select("q1_ai_understanding"), use_container_width=True)
with c2:
    st.plotly_chart(plot_single_select("q2_adoption_level"), use_container_width=True)

st.divider()

# ── Category B: Lesson Planning & Assessments ────────────────────────────────

st.subheader("Lesson Planning & Assessments")
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_single_select("q3_lesson_plan_usage"), use_container_width=True)
with c2:
    st.plotly_chart(plot_multiselect("q4_assessment_usage"), use_container_width=True)

st.divider()

# ── Category C: Administrative Efficiency ────────────────────────────────────

st.subheader("Administrative Efficiency")
st.plotly_chart(plot_multiselect("q5_admin_ai_usage"), use_container_width=True)

st.divider()

# ── Category D: Data Analytics & Decision Making ─────────────────────────────

st.subheader("Data Analytics & Decision Making")
q6_counts = df["q6_data_analytics"].value_counts()
fig_q6 = px.pie(
    names=q6_counts.index,
    values=q6_counts.values,
    title="Q6. Does your school use data analytics for decisions?",
    hole=0.4,
    color_discrete_sequence=px.colors.qualitative.Vivid,
)
fig_q6.update_layout(height=400, margin=dict(l=20, r=20, t=40, b=20))
st.plotly_chart(fig_q6, use_container_width=True)

st.divider()

# ── Category E: Student Engagement & Personalization ─────────────────────────

st.subheader("Student Engagement & Personalization")
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_single_select("q7_personalization"), use_container_width=True)
with c2:
    fig_q8 = px.histogram(
        df,
        x="q8_personalization_importance",
        nbins=10,
        title="Q8. Importance of AI Personalization (1–10)",
        labels={"q8_personalization_importance": "Rating", "count": "Responses"},
        color_discrete_sequence=["#FF4B4B"],
    )
    fig_q8.add_vline(x=avg_importance, line_dash="dash", line_color="red", annotation_text=f"Mean: {avg_importance:.1f}")
    fig_q8.update_layout(height=300, margin=dict(l=20, r=20, t=40, b=20))
    st.plotly_chart(fig_q8, use_container_width=True)

st.divider()

# ── Category F: Barriers & Training Needs ────────────────────────────────────

st.subheader("Barriers & Training Needs")
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(plot_multiselect("q9_barriers"), use_container_width=True)
with c2:
    st.plotly_chart(plot_single_select("q10_training_needs"), use_container_width=True)

st.divider()

# ── Demographics ──────────────────────────────────────────────────────────────

st.subheader("Demographics")
c1, c2 = st.columns(2)
with c1:
    board_counts = df["board"].value_counts()
    fig_board = px.bar(
        x=board_counts.values,
        y=board_counts.index,
        orientation="h",
        title="Responses by Board Affiliation",
        labels={"x": "Responses", "y": ""},
        color_discrete_sequence=["#FF4B4B"],
    )
    fig_board.update_layout(yaxis=dict(autorange="reversed"), height=300, margin=dict(l=20, r=20, t=40, b=20))
    st.plotly_chart(fig_board, use_container_width=True)
with c2:
    size_counts = df["school_size"].value_counts()
    fig_size = px.bar(
        x=size_counts.values,
        y=size_counts.index,
        orientation="h",
        title="Responses by School Size",
        labels={"x": "Responses", "y": ""},
        color_discrete_sequence=["#636EFA"],
    )
    fig_size.update_layout(yaxis=dict(autorange="reversed"), height=300, margin=dict(l=20, r=20, t=40, b=20))
    st.plotly_chart(fig_size, use_container_width=True)

st.divider()

# ── Excel Download ────────────────────────────────────────────────────────────

st.subheader("Download Responses")


@st.cache_data
def prepare_excel(response_count: int) -> bytes:
    """Convert all responses to an Excel file in memory.

    The response_count arg is used as a cache key so the file is
    regenerated whenever new responses arrive.
    """
    raw_df = get_all_responses()
    export_df = raw_df.copy()
    # Convert JSON arrays to semicolon-separated strings for readability
    multiselect_cols = ["q4_assessment_usage", "q5_admin_ai_usage", "q9_barriers"]
    for col in multiselect_cols:
        export_df[col] = export_df[col].apply(
            lambda x: "; ".join(json.loads(x)) if isinstance(x, str) and x.startswith("[") else x
        )
    # Rename columns for readability
    export_df = export_df.rename(columns={k: v for k, v in COLUMN_LABELS.items() if k in export_df.columns})
    buf = io.BytesIO()
    export_df.to_excel(buf, index=False, engine="openpyxl", sheet_name="Responses")
    return buf.getvalue()


excel_data = prepare_excel(len(df))

st.download_button(
    label="Download All Responses as Excel",
    data=excel_data,
    file_name="ai_in_schools_survey_responses.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    type="primary",
    use_container_width=True,
)

st.caption(f"Total rows: {len(df)}")
