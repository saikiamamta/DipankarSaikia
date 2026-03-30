"""
Google Sheets database helpers for the AI in Schools survey.

Uses a Google Sheets spreadsheet as the persistent backend so data
survives Streamlit Community Cloud reboots.

Setup:
1. Create a Google Cloud service account and download the JSON key.
2. Create a Google Sheet and share it (Editor) with the service account email.
3. Add credentials to .streamlit/secrets.toml (see secrets_template.toml).
"""

import json
from datetime import datetime

import gspread
import pandas as pd
import streamlit as st
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

COLUMNS = [
    "id",
    "submitted_at",
    "school_name",
    "city",
    "board",
    "school_size",
    "q1_ai_understanding",
    "q2_adoption_level",
    "q3_lesson_plan_usage",
    "q4_assessment_usage",
    "q5_admin_ai_usage",
    "q6_data_analytics",
    "q7_personalization",
    "q8_personalization_importance",
    "q9_barriers",
    "q10_training_needs",
]


@st.cache_resource
def _get_worksheet():
    """Authenticate and return the first worksheet of the configured spreadsheet."""
    creds_dict = dict(st.secrets["gcp_service_account"])
    creds = Credentials.from_service_account_info(creds_dict, scopes=SCOPES)
    client = gspread.authorize(creds)
    sheet = client.open(st.secrets["spreadsheet"]["name"])
    return sheet.sheet1


def init_db():
    """Ensure the header row exists in the Google Sheet."""
    ws = _get_worksheet()
    existing = ws.row_values(1)
    if not existing:
        ws.append_row(COLUMNS, value_input_option="RAW")


def insert_response(data: dict):
    """Append a single survey response as a new row."""
    ws = _get_worksheet()
    # Determine next ID
    all_values = ws.get_all_values()
    next_id = len(all_values)  # row 1 is header, so len gives next id

    row = [
        next_id,
        datetime.now().isoformat(timespec="seconds"),
        data.get("school_name", ""),
        data.get("city", ""),
        data.get("board", ""),
        data.get("school_size", ""),
        data["q1_ai_understanding"],
        data["q2_adoption_level"],
        data["q3_lesson_plan_usage"],
        json.dumps(data["q4_assessment_usage"]),
        json.dumps(data["q5_admin_ai_usage"]),
        data["q6_data_analytics"],
        data["q7_personalization"],
        data["q8_personalization_importance"],
        json.dumps(data["q9_barriers"]),
        data["q10_training_needs"],
    ]
    ws.append_row(row, value_input_option="RAW")


@st.cache_data(ttl=30)
def get_all_responses() -> pd.DataFrame:
    """Fetch all responses as a DataFrame."""
    ws = _get_worksheet()
    records = ws.get_all_values()
    if len(records) <= 1:
        return pd.DataFrame(columns=COLUMNS)
    df = pd.DataFrame(records[1:], columns=records[0])
    # Convert numeric column
    if "q8_personalization_importance" in df.columns:
        df["q8_personalization_importance"] = pd.to_numeric(
            df["q8_personalization_importance"], errors="coerce"
        ).fillna(5).astype(int)
    return df


def get_response_count() -> int:
    """Return the total number of responses."""
    ws = _get_worksheet()
    all_values = ws.get_all_values()
    return max(0, len(all_values) - 1)  # subtract header row
