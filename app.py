import os
import pickle
import warnings

import streamlit as st
from streamlit_option_menu import option_menu

warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Health Assistant",
    layout="wide",
)

working_dir = os.path.dirname(os.path.abspath(__file__))

diabetes_model = pickle.load(open(f"{working_dir}/saved_models/diabetes_model.sav", "rb"))
heart_disease_model = pickle.load(open(f"{working_dir}/saved_models/heart_disease_model.sav", "rb"))
parkinsons_model = pickle.load(open(f"{working_dir}/saved_models/parkinsons_model.sav", "rb"))


def load_styles():
    st.markdown(
        """
        <style>
            :root {
                --bg: #080c14;
                --surface: #111827;
                --surface-soft: #172033;
                --surface-raised: #1f2937;
                --text: #f8fafc;
                --muted: #cbd5e1;
                --muted-strong: #e2e8f0;
                --line: #334155;
                --brand: #38bdf8;
                --brand-dark: #2563eb;
                --success: #34d399;
                --danger: #fb7185;
            }

            .stApp {
                background:
                    radial-gradient(circle at top left, rgba(56, 189, 248, 0.16), transparent 30rem),
                    radial-gradient(circle at bottom right, rgba(37, 99, 235, 0.12), transparent 34rem),
                    linear-gradient(180deg, #080c14 0%, #0f172a 100%);
                color: var(--text);
            }

            [data-testid="stSidebar"] {
                background: #050816;
                border-right: 1px solid rgba(148, 163, 184, 0.22);
            }

            [data-testid="stSidebar"] * {
                color: #f8fafc;
            }

            [data-testid="stHeader"] {
                background: rgba(8, 12, 20, 0.82);
            }

            [data-testid="stToolbar"] button,
            [data-testid="stToolbar"] [role="button"],
            [data-testid="stHeader"] button,
            [data-testid="stHeader"] [role="button"] {
                color: #f8fafc !important;
            }

            [data-testid="stToolbar"] svg,
            [data-testid="stHeader"] svg {
                fill: #f8fafc !important;
                color: #f8fafc !important;
            }

            [data-testid="stToolbar"] button:hover,
            [data-testid="stHeader"] button:hover {
                background: rgba(148, 163, 184, 0.18) !important;
            }

            .main .block-container {
                max-width: 1220px;
                padding-top: 2rem;
                padding-bottom: 3rem;
            }

            .hero {
                border: 1px solid var(--line);
                border-radius: 18px;
                padding: 1.5rem;
                background: linear-gradient(135deg, rgba(17, 24, 39, 0.98), rgba(15, 23, 42, 0.94));
                box-shadow: 0 18px 45px rgba(0, 0, 0, 0.28);
                margin-bottom: 1.25rem;
            }

            .eyebrow {
                color: var(--brand);
                font-size: 0.78rem;
                font-weight: 800;
                letter-spacing: 0.08em;
                text-transform: uppercase;
                margin-bottom: 0.35rem;
            }

            .hero h1 {
                color: var(--text);
                font-size: clamp(2rem, 4vw, 3.5rem);
                line-height: 1.05;
                margin: 0;
                letter-spacing: 0;
            }

            .hero p {
                color: var(--muted-strong);
                font-size: 1rem;
                margin: 0.75rem 0 0;
                max-width: 760px;
            }

            .stats-row {
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 0.75rem;
                margin: 1rem 0 1.25rem;
            }

            .stat-card {
                background: rgba(17, 24, 39, 0.96);
                border: 1px solid var(--line);
                border-radius: 12px;
                padding: 1rem;
                box-shadow: 0 10px 28px rgba(0, 0, 0, 0.22);
            }

            .stat-card span {
                color: var(--muted);
                display: block;
                font-size: 0.82rem;
                font-weight: 700;
                margin-bottom: 0.35rem;
            }

            .stat-card strong {
                color: var(--text);
                display: block;
                font-size: 1.45rem;
            }

            .section-title {
                color: var(--text);
                font-size: 1.25rem;
                font-weight: 800;
                margin: 1rem 0 0.2rem;
            }

            .section-copy {
                color: var(--muted);
                margin: 0 0 1rem;
            }

            [data-testid="stForm"] {
                background: rgba(17, 24, 39, 0.96);
                border: 1px solid var(--line);
                border-radius: 16px;
                padding: 1.1rem;
                box-shadow: 0 14px 36px rgba(0, 0, 0, 0.26);
            }

            [data-testid="stNumberInput"] label,
            [data-testid="stSelectbox"] label {
                color: var(--text) !important;
                font-weight: 700;
            }

            [data-testid="stNumberInput"] input {
                background: #0f172a;
                border: 1px solid #475569;
                border-radius: 10px;
                color: #f8fafc;
            }

            [data-testid="stNumberInput"] button {
                background: #1e293b;
                border-color: #475569;
                color: #f8fafc;
            }

            [data-testid="stNumberInput"] svg {
                fill: #f8fafc;
            }

            [data-testid="stMarkdownContainer"] p,
            [data-testid="stMarkdownContainer"] li,
            [data-testid="stMarkdownContainer"] span {
                color: inherit;
            }

            .stButton > button,
            .stFormSubmitButton > button {
                background: linear-gradient(135deg, #38bdf8, #2563eb);
                border: 0;
                border-radius: 12px;
                box-shadow: 0 12px 26px rgba(37, 99, 235, 0.34);
                color: white;
                font-weight: 800;
                min-height: 3rem;
                width: 100%;
            }

            .stButton > button:hover,
            .stFormSubmitButton > button:hover {
                border: 0;
                color: white;
                transform: translateY(-1px);
            }

            .result-card {
                border-radius: 16px;
                padding: 1.1rem 1.2rem;
                margin-top: 1rem;
                border: 1px solid var(--line);
                background: var(--surface);
                box-shadow: 0 14px 36px rgba(0, 0, 0, 0.26);
            }

            .result-card h3 {
                color: var(--text);
                margin: 0 0 0.35rem;
            }

            .result-card p {
                color: var(--muted-strong);
                margin: 0;
            }

            .result-positive {
                border-left: 6px solid var(--danger);
            }

            .result-negative {
                border-left: 6px solid var(--success);
            }

            .sidebar-title {
                font-size: 1.2rem;
                font-weight: 900;
                line-height: 1.2;
                margin: 0.75rem 0 0.25rem;
            }

            .sidebar-copy {
                color: #dbeafe !important;
                font-size: 0.9rem;
                margin-bottom: 1rem;
            }

            [data-testid="stAlert"] {
                background: rgba(250, 204, 21, 0.12);
                border: 1px solid rgba(250, 204, 21, 0.35);
                border-radius: 12px;
                color: #fef9c3;
            }

            [data-testid="stAlert"] p {
                color: #fef9c3;
            }

            hr {
                border-color: var(--line);
            }

            @media (max-width: 760px) {
                .stats-row {
                    grid-template-columns: 1fr;
                }

                .hero {
                    padding: 1.15rem;
                    border-radius: 14px;
                }
            }

            @media (prefers-color-scheme: light) {
                :root {
                    --surface: #ffffff;
                    --surface-soft: #f1f5f9;
                    --surface-raised: #e2e8f0;
                    --text: #0f172a;
                    --muted: #475569;
                    --muted-strong: #334155;
                    --line: #cbd5e1;
                    --brand: #0369a1;
                    --brand-dark: #1d4ed8;
                    --success: #047857;
                    --danger: #be123c;
                }

                .stApp {
                    background:
                        radial-gradient(circle at top left, rgba(14, 165, 233, 0.12), transparent 30rem),
                        radial-gradient(circle at bottom right, rgba(37, 99, 235, 0.10), transparent 34rem),
                        linear-gradient(180deg, #f8fafc 0%, #e2e8f0 100%);
                    color: var(--text);
                }

                [data-testid="stSidebar"] {
                    background: #ffffff;
                    border-right: 1px solid #cbd5e1;
                }

                [data-testid="stHeader"] {
                    background: rgba(248, 250, 252, 0.82);
                }

                [data-testid="stToolbar"] button,
                [data-testid="stToolbar"] [role="button"],
                [data-testid="stHeader"] button,
                [data-testid="stHeader"] [role="button"] {
                    color: #0f172a !important;
                }

                [data-testid="stToolbar"] svg,
                [data-testid="stHeader"] svg {
                    fill: #0f172a !important;
                    color: #0f172a !important;
                }

                [data-testid="stToolbar"] button:hover,
                [data-testid="stHeader"] button:hover {
                    background: rgba(15, 23, 42, 0.08) !important;
                }

                [data-testid="stSidebar"] *,
                .sidebar-title {
                    color: #0f172a;
                }

                [data-testid="stSidebar"] .nav-link {
                    color: #0f172a !important;
                }

                [data-testid="stSidebar"] .nav-link * {
                    color: inherit !important;
                }

                [data-testid="stSidebar"] .nav-link.active,
                [data-testid="stSidebar"] .nav-link.active * {
                    color: #ffffff !important;
                }

                .sidebar-copy {
                    color: #475569 !important;
                }

                .hero {
                    background: rgba(255, 255, 255, 0.94);
                    box-shadow: 0 18px 45px rgba(15, 23, 42, 0.10);
                }

                .stat-card,
                [data-testid="stForm"],
                .result-card {
                    background: rgba(255, 255, 255, 0.96);
                    box-shadow: 0 14px 36px rgba(15, 23, 42, 0.08);
                }

                [data-testid="stNumberInput"] input {
                    background: #ffffff;
                    border: 1px solid #94a3b8;
                    color: #0f172a;
                }

                [data-testid="stNumberInput"] button {
                    background: #f1f5f9;
                    border-color: #94a3b8;
                    color: #0f172a;
                }

                [data-testid="stNumberInput"] svg {
                    fill: #0f172a;
                }

                [data-testid="stAlert"] {
                    background: #fffbeb;
                    border: 1px solid #f59e0b;
                    color: #78350f;
                }

                [data-testid="stAlert"] p {
                    color: #78350f;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title, subtitle):
    st.markdown(
        f"""
        <section class="hero">
            <div class="eyebrow">Multiple Disease Prediction System</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </section>
        """,
        unsafe_allow_html=True,
    )


def model_stats(active_name, accuracy, inputs):
    st.markdown(
        f"""
        <div class="stats-row">
            <div class="stat-card"><span>Selected model</span><strong>{active_name}</strong></div>
            <div class="stat-card"><span>Reported accuracy</span><strong>{accuracy}</strong></div>
            <div class="stat-card"><span>Input fields</span><strong>{inputs}</strong></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def form_intro(title, copy):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<p class="section-copy">{copy}</p>', unsafe_allow_html=True)


def number_grid(fields, columns=3):
    values = []
    cols = st.columns(columns)

    for index, field in enumerate(fields):
        with cols[index % columns]:
            value = st.number_input(
                field["label"],
                min_value=field.get("min_value"),
                max_value=field.get("max_value"),
                value=field.get("value", 0.0),
                step=field.get("step", 1.0),
                format=field.get("format", "%.3f"),
                help=field.get("help"),
            )
            values.append(float(value))

    return values


def render_result(title, message, positive):
    result_class = "result-positive" if positive else "result-negative"
    st.markdown(
        f"""
        <div class="result-card {result_class}">
            <h3>{title}</h3>
            <p>{message}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


diabetes_fields = [
    {"label": "Number of Pregnancies", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Glucose Level", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Blood Pressure", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Skin Thickness", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Insulin Level", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "BMI", "min_value": 0.0, "step": 0.1, "format": "%.1f"},
    {"label": "Diabetes Pedigree Function", "min_value": 0.0, "step": 0.001, "format": "%.3f"},
    {"label": "Age", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
]

heart_fields = [
    {"label": "Age", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Sex", "min_value": 0.0, "step": 1.0, "format": "%.0f", "help": "Use the same encoding as the training dataset."},
    {"label": "Chest Pain Type", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Resting Blood Pressure", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Serum Cholesterol", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Fasting Blood Sugar > 120 mg/dl", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Resting ECG Results", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Maximum Heart Rate", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Exercise Induced Angina", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "ST Depression", "step": 0.1, "format": "%.1f"},
    {"label": "Peak Exercise ST Slope", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Major Vessels Colored", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
    {"label": "Thal", "min_value": 0.0, "step": 1.0, "format": "%.0f"},
]

parkinsons_fields = [
    {"label": "MDVP:Fo(Hz)", "step": 0.001},
    {"label": "MDVP:Fhi(Hz)", "step": 0.001},
    {"label": "MDVP:Flo(Hz)", "step": 0.001},
    {"label": "MDVP:Jitter(%)", "step": 0.001},
    {"label": "MDVP:Jitter(Abs)", "step": 0.000001, "format": "%.6f"},
    {"label": "MDVP:RAP", "step": 0.001},
    {"label": "MDVP:PPQ", "step": 0.001},
    {"label": "Jitter:DDP", "step": 0.001},
    {"label": "MDVP:Shimmer", "step": 0.001},
    {"label": "MDVP:Shimmer(dB)", "step": 0.001},
    {"label": "Shimmer:APQ3", "step": 0.001},
    {"label": "Shimmer:APQ5", "step": 0.001},
    {"label": "MDVP:APQ", "step": 0.001},
    {"label": "Shimmer:DDA", "step": 0.001},
    {"label": "NHR", "step": 0.001},
    {"label": "HNR", "step": 0.001},
    {"label": "RPDE", "step": 0.001},
    {"label": "DFA", "step": 0.001},
    {"label": "spread1", "step": 0.001},
    {"label": "spread2", "step": 0.001},
    {"label": "D2", "step": 0.001},
    {"label": "PPE", "step": 0.001},
]


load_styles()

with st.sidebar:
    st.markdown('<div class="sidebar-title">Health Assistant</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sidebar-copy">Choose a predictor and enter the clinical measurements.</div>',
        unsafe_allow_html=True,
    )

    selected = option_menu(
        "Prediction Modules",
        ["Diabetes Prediction", "Heart Disease Prediction", "Parkinsons Prediction"],
        menu_icon="hospital-fill",
        icons=["activity", "heart", "person"],
        default_index=0,
        styles={
            "container": {"padding": "0", "background-color": "transparent"},
            "icon": {"color": "#93c5fd", "font-size": "18px"},
            "nav-link": {
                "font-size": "15px",
                "font-weight": "700",
                "text-align": "left",
                "margin": "0 0 8px",
                "border-radius": "12px",
                "padding": "12px 14px",
                "color": "#e5e7eb",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #2563eb, #1d4ed8)",
                "color": "#ffffff",
            },
        },
    )

st.warning(
    "This app is for machine-learning demonstration only and is not a substitute for professional medical advice."
)

if selected == "Diabetes Prediction":
    page_header(
        "Diabetes Prediction",
        "Estimate diabetes risk from eight patient measurements using the saved SVC model.",
    )
    model_stats("SVC", "78%", len(diabetes_fields))
    form_intro("Patient Measurements", "Fill the values below and run the prediction.")

    with st.form("diabetes_form"):
        diabetes_input = number_grid(diabetes_fields, columns=4)
        submitted = st.form_submit_button("Run Diabetes Prediction")

    if submitted:
        diab_prediction = diabetes_model.predict([diabetes_input])
        if diab_prediction[0] == 1:
            render_result("Diabetes risk detected", "The model predicts that the person is diabetic.", True)
        else:
            render_result("No diabetes risk detected", "The model predicts that the person is not diabetic.", False)

if selected == "Heart Disease Prediction":
    page_header(
        "Heart Disease Prediction",
        "Evaluate heart disease likelihood from clinical measurements using the saved Logistic Regression model.",
    )
    model_stats("Logistic Regression", "82%", len(heart_fields))
    form_intro("Cardiac Measurements", "Fill the values below and run the prediction.")

    with st.form("heart_form"):
        heart_input = number_grid(heart_fields, columns=4)
        submitted = st.form_submit_button("Run Heart Disease Prediction")

    if submitted:
        heart_prediction = heart_disease_model.predict([heart_input])
        if heart_prediction[0] == 1:
            render_result("Heart disease risk detected", "The model predicts that the person may have heart disease.", True)
        else:
            render_result("No heart disease risk detected", "The model predicts no heart disease risk for this input.", False)

if selected == "Parkinsons Prediction":
    page_header(
        "Parkinson's Disease Prediction",
        "Analyze vocal measurement features using the saved Parkinson's SVC model.",
    )
    model_stats("SVC", "88%", len(parkinsons_fields))
    form_intro("Voice Measurements", "Fill the values below and run the prediction.")

    with st.form("parkinsons_form"):
        parkinsons_input = number_grid(parkinsons_fields, columns=4)
        submitted = st.form_submit_button("Run Parkinson's Prediction")

    if submitted:
        parkinsons_prediction = parkinsons_model.predict([parkinsons_input])
        if parkinsons_prediction[0] == 1:
            render_result("Parkinson's risk detected", "The model predicts that the person may have Parkinson's disease.", True)
        else:
            render_result("No Parkinson's risk detected", "The model predicts no Parkinson's disease risk for this input.", False)
