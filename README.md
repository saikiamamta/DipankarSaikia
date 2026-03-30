# AI in Schools Survey

A Streamlit application to survey private school principals in India on AI adoption and usage across their schools.

## Features

- **Survey Form:** 10 questions across 6 categories gauging AI awareness, adoption, and barriers
- **Dynamic Dashboard:** Interactive Plotly charts analyzing all responses
- **Excel Export:** Download all responses as `.xlsx`
- **SQLite Storage:** Zero-setup, reliable local data persistence

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Structure

- `app.py` - Home page
- `pages/1_Survey.py` - Survey form
- `pages/2_Dashboard.py` - Analytics dashboard with Excel download
- `survey_config.py` - Question definitions (single source of truth)
- `db.py` - SQLite database helpers
