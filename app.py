import streamlit as st
import google.generativeai as genai
import pdfplumber
import json
import os

# ── Page config ────────────────────────────────────────────────
st.set_page_config(
    page_title="ATS Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ── Custom CSS ─────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0f0f0f; color: #e0e0e0; }
    .stApp { background-color: #0f0f0f; }
    .score-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border: 1px solid #0f3460;
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        margin: 8px 0;
    }
    .score-number {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00d2ff, #7b2ff7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .skill-tag {
        display: inline-block;
        background: #1e3a5f;
        border: 1px solid #2e6da4;
        border-radius: 20px;
        padding: 4px 12px;
        margin: 3px;
        font-size: 0.8rem;
        color: #7ec8e3;
    }
    .missing-tag {
        display: inline-block;
        background: #3d1a1a;
        border: 1px solid #8b3a3a;
        border-radius: 20px;
        padding: 4px 12px;
        margin: 3px;
        font-size: 0.8rem;
        color: #e07070;
    }
    .section-header {
        font-size: 1.1rem;
        font-weight: 700;
        color: #00d2ff;
        border-bottom: 2px solid #0f3460;
        padding-bottom: 6px;
        margin: 16px 0 10px 0;
    }
    .stButton > button {
        background: linear-gradient(135deg, #00d2ff, #7b2ff7);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        padding: 12px 24px;
        width: 100%;
        font-size: 1rem;
    }
    .stButton > button:hover { opacity: 0.9; }
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────
st.markdown("## 📄 ATS Resume Analyzer")
st.markdown("*Upload your resume + paste a job description → get an instant ATS score & action plan*")
st.markdown("---")

# ── API Key setup ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Setup")
    api_key = st.text_input("Google Gemini API Key", type="password",
                            help="Get free key at: aistudio.google.com")
    st.markdown("---")
    st.markdown("**How it works:**")
    st.markdown("1. Upload your resume PDF")
    st.markdown("2. Paste the job description")
    st.markdown("3. Click Analyze")
    st.markdown("4. Get your ATS score & fixes")
    st.markdown("---")
    st.markdown("Built with Gemini 1.5 Flash + Streamlit")

# ── Main Layout ────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📎 Your Resume")
    resume_file = st.file_uploader("Upload PDF", type=["pdf"])
    if resume_file:
        st.success(f"✅ {resume_file.name} uploaded")

    st.markdown("### 📋 Job Description")
    job_desc = st.text_area(
        "Paste the full job description here",
        height=250,
        placeholder="Paste the job description you're applying for..."
    )

with col2:
    st.markdown("### 📊 Analysis Results")
    results_placeholder = st.empty()
    results_placeholder.info("Upload your resume and paste a job description to get started.")

# ── Analyze button ─────────────────────────────────────────────
if st.button("🚀 Analyze My Resume"):
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not resume_file:
        st.error("Please upload your resume PDF.")
    elif not job_desc.strip():
        st.error("Please paste the job description.")
    else:
        with st.spinner("Analyzing your resume with AI..."):
            try:
                # Extract text from PDF
                resume_text = ""
                with pdfplumber.open(resume_file) as pdf:
                    for page in pdf.pages:
                        resume_text += page.extract_text() or ""

                # Setup Gemini
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel("gemini-1.5-flash")

                prompt = f"""
You are an expert ATS (Applicant Tracking System) and resume coach.

Analyze this resume against the job description and return ONLY valid JSON (no markdown, no backticks).

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_desc}

Return this exact JSON structure:
{{
  "ats_score": <integer 0-100>,
  "score_reason": "<1 sentence explaining the score>",
  "matched_skills": ["skill1", "skill2", ...],
  "missing_skills": ["skill1", "skill2", ...],
  "strengths": ["strength1", "strength2", "strength3"],
  "improvements": ["improvement1", "improvement2", "improvement3"],
  "keywords_to_add": ["keyword1", "keyword2", ...],
  "summary_rewrite": "<rewritten 2-3 sentence professional summary tailored to this job>"
}}
"""
                response = model.generate_content(prompt)
                raw = response.text.strip()
                # Clean up if Gemini wraps in markdown
                if raw.startswith("```"):
                    raw = raw.split("```")[1]
                    if raw.startswith("json"):
                        raw = raw[4:]
                data = json.loads(raw.strip())

                # ── Display results ────────────────────────────
                with col2:
                    results_placeholder.empty()

                    score = data.get("ats_score", 0)
                    color = "#00c853" if score >= 70 else "#ff9800" if score >= 50 else "#f44336"

                    st.markdown(f"""
                    <div class="score-card">
                        <div style="font-size:0.9rem; color:#888; margin-bottom:4px;">ATS MATCH SCORE</div>
                        <div class="score-number">{score}/100</div>
                        <div style="font-size:0.85rem; color:#aaa; margin-top:6px;">{data.get('score_reason','')}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Skills columns
                    sc1, sc2 = st.columns(2)
                    with sc1:
                        st.markdown('<div class="section-header">✅ Matched Skills</div>', unsafe_allow_html=True)
                        tags = " ".join([f'<span class="skill-tag">{s}</span>'
                                         for s in data.get("matched_skills", [])])
                        st.markdown(tags or "None found", unsafe_allow_html=True)
                    with sc2:
                        st.markdown('<div class="section-header">❌ Missing Skills</div>', unsafe_allow_html=True)
                        tags = " ".join([f'<span class="missing-tag">{s}</span>'
                                         for s in data.get("missing_skills", [])])
                        st.markdown(tags or "None missing!", unsafe_allow_html=True)

                    # Strengths & Improvements
                    st.markdown('<div class="section-header">💪 Strengths</div>', unsafe_allow_html=True)
                    for s in data.get("strengths", []):
                        st.markdown(f"• {s}")

                    st.markdown('<div class="section-header">🔧 Top Improvements</div>', unsafe_allow_html=True)
                    for i in data.get("improvements", []):
                        st.markdown(f"• {i}")

                    st.markdown('<div class="section-header">🔑 Keywords to Add</div>', unsafe_allow_html=True)
                    kw = " ".join([f'<span class="skill-tag">{k}</span>'
                                   for k in data.get("keywords_to_add", [])])
                    st.markdown(kw, unsafe_allow_html=True)

                    st.markdown('<div class="section-header">✍️ Suggested Summary Rewrite</div>',
                                unsafe_allow_html=True)
                    st.info(data.get("summary_rewrite", ""))

            except json.JSONDecodeError:
                st.error("Could not parse AI response. Please try again.")
            except Exception as e:
                st.error(f"Error: {str(e)}")
