"""
SQLite database helpers for the AI in Schools survey.
"""

import json
import sqlite3
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

DB_PATH = Path(__file__).parent / "survey_data.db"


def get_connection():
    """Return a SQLite connection with WAL mode for better concurrency."""
    conn = sqlite3.connect(str(DB_PATH), timeout=10)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db():
    """Create the responses table if it doesn't exist."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            submitted_at TEXT NOT NULL,
            school_name TEXT,
            city TEXT,
            board TEXT,
            school_size TEXT,
            q1_ai_understanding TEXT NOT NULL,
            q2_adoption_level TEXT NOT NULL,
            q3_lesson_plan_usage TEXT NOT NULL,
            q4_assessment_usage TEXT NOT NULL,
            q5_admin_ai_usage TEXT NOT NULL,
            q6_data_analytics TEXT NOT NULL,
            q7_personalization TEXT NOT NULL,
            q8_personalization_importance INTEGER NOT NULL,
            q9_barriers TEXT NOT NULL,
            q10_training_needs TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def insert_response(data: dict):
    """Insert a single survey response. Multiselect values should be lists."""
    conn = get_connection()
    row = {
        "submitted_at": datetime.now().isoformat(timespec="seconds"),
        "school_name": data.get("school_name", ""),
        "city": data.get("city", ""),
        "board": data.get("board", ""),
        "school_size": data.get("school_size", ""),
        "q1_ai_understanding": data["q1_ai_understanding"],
        "q2_adoption_level": data["q2_adoption_level"],
        "q3_lesson_plan_usage": data["q3_lesson_plan_usage"],
        "q4_assessment_usage": json.dumps(data["q4_assessment_usage"]),
        "q5_admin_ai_usage": json.dumps(data["q5_admin_ai_usage"]),
        "q6_data_analytics": data["q6_data_analytics"],
        "q7_personalization": data["q7_personalization"],
        "q8_personalization_importance": data["q8_personalization_importance"],
        "q9_barriers": json.dumps(data["q9_barriers"]),
        "q10_training_needs": data["q10_training_needs"],
    }
    columns = ", ".join(row.keys())
    placeholders = ", ".join(["?"] * len(row))
    conn.execute(
        f"INSERT INTO responses ({columns}) VALUES ({placeholders})",
        list(row.values()),
    )
    conn.commit()
    conn.close()


@st.cache_data(ttl=30)
def get_all_responses() -> pd.DataFrame:
    """Fetch all responses as a DataFrame."""
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM responses ORDER BY id", conn)
    conn.close()
    return df


def get_response_count() -> int:
    """Return the total number of responses."""
    conn = get_connection()
    cursor = conn.execute("SELECT COUNT(*) FROM responses")
    count = cursor.fetchone()[0]
    conn.close()
    return count
