"""
Single source of truth for all survey questions, categories, and metadata fields.
"""

CATEGORIES = [
    "Awareness & Adoption",
    "Lesson Planning & Assessments",
    "Administrative Efficiency",
    "Data Analytics & Decision Making",
    "Student Engagement & Personalization",
    "Barriers & Training Needs",
]

QUESTIONS = [
    {
        "id": "q1_ai_understanding",
        "number": 1,
        "category": "Awareness & Adoption",
        "text": "How would you rate your personal understanding of Artificial Intelligence and its applications in education?",
        "type": "radio",
        "options": [
            "Minimal — I have heard the term but don't know much",
            "Basic — I understand the general concept",
            "Moderate — I have explored some AI tools",
            "Advanced — I actively use AI tools and understand their capabilities",
        ],
    },
    {
        "id": "q2_adoption_level",
        "number": 2,
        "category": "Awareness & Adoption",
        "text": "What is the current level of AI adoption in your school?",
        "type": "radio",
        "options": [
            "No adoption — we have not started exploring AI",
            "Exploring — a few teachers are experimenting individually",
            "Early adoption — some departments are using AI tools",
            "Established — AI tools are integrated into multiple workflows",
        ],
    },
    {
        "id": "q3_lesson_plan_usage",
        "number": 3,
        "category": "Lesson Planning & Assessments",
        "text": "Are teachers in your school currently using AI tools (e.g., ChatGPT, Gemini, Copilot) for creating lesson plans?",
        "type": "radio",
        "options": [
            "Not at all",
            "A few teachers are trying it informally",
            "Several teachers use it regularly",
            "It is widely adopted across the school",
        ],
    },
    {
        "id": "q4_assessment_usage",
        "number": 4,
        "category": "Lesson Planning & Assessments",
        "text": "How are AI tools being used for student assessments in your school? (Select all that apply)",
        "type": "multiselect",
        "options": [
            "Not used for assessments",
            "Generating question papers",
            "Creating rubrics",
            "Automated grading or feedback",
            "Analyzing student performance data",
            "Personalizing tests based on student level",
        ],
    },
    {
        "id": "q5_admin_ai_usage",
        "number": 5,
        "category": "Administrative Efficiency",
        "text": "In which administrative areas, if any, is your school using or considering AI? (Select all that apply)",
        "type": "multiselect",
        "options": [
            "Not using AI for administration",
            "Timetable or schedule generation",
            "Attendance tracking and reporting",
            "Fee management and reminders",
            "Communication with parents",
            "Staff performance review",
        ],
    },
    {
        "id": "q6_data_analytics",
        "number": 6,
        "category": "Data Analytics & Decision Making",
        "text": "Does your school use any data analytics (AI-powered or otherwise) to inform academic or operational decisions?",
        "type": "radio",
        "options": [
            "No, decisions are based on experience and intuition",
            "We use basic spreadsheets and reports",
            "We use dedicated software but not AI-powered",
            "Yes, we use AI-powered analytics tools",
        ],
    },
    {
        "id": "q7_personalization",
        "number": 7,
        "category": "Student Engagement & Personalization",
        "text": "Is your school using or exploring AI for personalized student learning (adaptive learning platforms, AI tutors, etc.)?",
        "type": "radio",
        "options": [
            "Not aware of such tools",
            "Aware but not exploring",
            "Exploring or piloting with a small group",
            "Actively using for multiple classes",
        ],
    },
    {
        "id": "q8_personalization_importance",
        "number": 8,
        "category": "Student Engagement & Personalization",
        "text": "On a scale of 1 to 10, how important do you think AI-driven personalization will be for your school in the next 2 years?",
        "type": "slider",
        "min_value": 1,
        "max_value": 10,
    },
    {
        "id": "q9_barriers",
        "number": 9,
        "category": "Barriers & Training Needs",
        "text": "What are the biggest barriers to adopting AI in your school? (Select up to 3)",
        "type": "multiselect",
        "max_selections": 3,
        "options": [
            "Lack of awareness or understanding",
            "Budget constraints",
            "Inadequate infrastructure (internet, devices)",
            "Resistance from teachers or staff",
            "Concerns about data privacy and safety",
            "No clear guidance or policy from management",
            "Lack of training programs",
            "Fear of replacing teachers",
        ],
    },
    {
        "id": "q10_training_needs",
        "number": 10,
        "category": "Barriers & Training Needs",
        "text": "What kind of AI training or support would be most valuable for your school?",
        "type": "radio",
        "options": [
            "Hands-on workshops for teachers on AI tools",
            "Leadership training for principals on AI strategy",
            "Ready-to-use AI-integrated lesson plan templates",
            "A dedicated AI coordinator or consultant for the school",
            "Online self-paced courses for staff",
        ],
    },
]

METADATA_FIELDS = [
    {
        "id": "school_name",
        "label": "School Name",
        "type": "text_input",
        "required": False,
        "placeholder": "Enter your school name (optional)",
    },
    {
        "id": "city",
        "label": "City / State",
        "type": "text_input",
        "required": True,
        "placeholder": "e.g., Bangalore, Karnataka",
    },
    {
        "id": "board",
        "label": "Board Affiliation",
        "type": "selectbox",
        "options": ["CBSE", "ICSE", "State Board", "IB", "Cambridge (IGCSE)", "Other"],
    },
    {
        "id": "school_size",
        "label": "Approximate Number of Students",
        "type": "selectbox",
        "options": ["Under 500", "500 – 1,000", "1,000 – 2,000", "2,000+"],
    },
]

# Column display names for Excel export
COLUMN_LABELS = {
    "id": "Response ID",
    "submitted_at": "Submitted At",
    "school_name": "School Name",
    "city": "City / State",
    "board": "Board Affiliation",
    "school_size": "School Size",
}
for q in QUESTIONS:
    COLUMN_LABELS[q["id"]] = f"Q{q['number']}: {q['text'][:80]}"
