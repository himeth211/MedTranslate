"""
app.py - Streamlit UI interface for the MedTranslate-AI application.
Provides a clinical high-contrast portal for decoding prescription files and text.
"""

import streamlit as st
from agent_server import process_prescription_input

# Set up page configurations
st.set_page_config(
    page_title="MedTranslate AI – Prescription Decoder",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom high-contrast clinical theme CSS injection
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

    /* Global styles */
    .stApp {
        background-color: #f8fafc;
        color: #0f172a;
        font-family: 'Inter', sans-serif;
    }

    header[data-testid="stHeader"] {
        display: none !important;
    }

    [data-testid="stToolbar"] {
        display: none !important;
    }

    /* Title styling */
    .title-container {
        text-align: center;
        padding: 20px 0;
        border-bottom: 2px solid #0f766e;
        margin-bottom: 30px;
    }
    .title-main {
        color: #0f766e;
        font-weight: 800;
        font-size: 2.2rem;
        margin-bottom: 5px;
    }
    .title-sub {
        color: #64748b;
        font-size: 1.1rem;
    }

    /* Force all textareas to white background */
    textarea {
        background-color: #ffffff !important;
        color: #0f172a !important;
        border: 1.5px solid #cbd5e1 !important;
        border-radius: 8px !important;
    }
    textarea:focus {
        border-color: #0f766e !important;
        box-shadow: 0 0 0 2px rgba(15, 118, 110, 0.15) !important;
    }

    /* Upload section styling — keep the native dropzone visible and clickable,
       style it to look like a blue button */
    [data-testid="stFileUploader"] {
        width: 100%;
    }
    [data-testid="stFileUploaderDropzone"] {
        background-color: #1d4ed8 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 20px !important;
        cursor: pointer !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        transition: background-color 0.2s ease, transform 0.15s ease !important;
    }
    [data-testid="stFileUploaderDropzone"]:hover {
        background-color: #1e40af !important;
        transform: translateY(-1px);
    }
    /* Hide drag-and-drop instructions text and 200MB limit, keep Browse button */
    [data-testid="stFileUploaderDropzoneInstructions"] {
        display: none !important;
    }
    [data-testid="stFileUploaderDropzone"] button {
        background: transparent !important;
        border: none !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        cursor: pointer !important;
        pointer-events: none;
    }
    .upload-hint {
        font-size: 0.77rem;
        color: #64748b;
        letter-spacing: 0.02em;
        margin-top: 6px;
        text-align: center;
    }

    /* Submit button */
    div[data-testid="stButton"] > button[kind="primary"] {
        background-color: #0f766e;
        border: none;
        border-radius: 10px;
        font-size: 1rem;
        font-weight: 700;
        letter-spacing: 0.3px;
        padding: 14px 28px;
        transition: background-color 0.2s ease, transform 0.1s ease;
    }
    div[data-testid="stButton"] > button[kind="primary"]:hover {
        background-color: #0d9488;
        transform: translateY(-1px);
    }
    div[data-testid="stButton"] > button[kind="primary"]:active {
        transform: translateY(0);
    }

    /* Section sub-labels */
    .section-label {
        font-weight: 700;
        font-size: 0.85rem;
        color: #475569;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 6px;
    }
</style>
""", unsafe_allow_html=True)

# Main Title Section
st.markdown("""
<div class="title-container">
    <div class="title-main">MedTranslate AI</div>
    <div class="title-sub">Prescription Decoder &amp; Medication Identifier</div>
</div>
""", unsafe_allow_html=True)

# Description banner
st.info(
    "**Beginner-Friendly Help**: Type or paste the prescription text below. "
    "Our clinical agent will parse the details to explain what the medications are. "
    "This tool never makes independent medical recommendations or changes dosages."
)

st.info(
    "Reminder: This information is intended to help explain your doctor’s prescription. "
    "It is not a substitute for professional medical advice, diagnosis, treatment, or consultation."
)

# ── Input Section ─────────────────────────────────────────────────────────────
PLACEHOLDER_TEXT = """Amoxicillin 500mg, 1 capsule 3 times daily for 7 days
Lisinopril 10mg, take 1 tablet by mouth daily
Metformin 500mg, take with meals twice a day"""

st.markdown('<div class="section-label">Enter Prescription Text</div>', unsafe_allow_html=True)
input_text = st.text_area(
    "Prescription text",
    height=220,
    placeholder=PLACEHOLDER_TEXT,
    label_visibility="collapsed"
)

# ── Submit Button ──────────────────────────────────────────────────────────────
st.write("")
btn_col = st.columns([1, 2, 1])
with btn_col[1]:
    submit_btn = st.button(
        "🔍 Translate & Identify Medications",
        use_container_width=True,
        type="primary"
    )

# ── Results ────────────────────────────────────────────────────────────────────
if submit_btn:
    if not input_text.strip():
        st.warning("Please enter prescription text first.")
    else:
        with st.spinner("Identifying medications..."):
            try:
                result = process_prescription_input(input_text)

                st.write("---")
                st.markdown(f"### {result['display_heading']}")

                col_what, col_warn = st.columns([1, 1], gap="large")

                with col_what:
                    st.markdown("#### What is this medication?")
                    st.write(result['explanation'])

                with col_warn:
                    st.markdown("#### Warnings")
                    st.markdown(result['warnings'])

            except ValueError as val_err:
                st.error(f"❌ Input Validation Error:\n{str(val_err)}")
            except Exception as e:
                st.error(f"❌ System Error:\nAn unexpected error occurred during processing: {str(e)}")
