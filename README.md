# 📄 ATS Resume Analyzer

An AI-powered resume analyzer that scores your resume against any job description, identifies skill gaps, and suggests improvements — built with Google Gemini and Streamlit.

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red?style=flat-square&logo=streamlit)
![Gemini](https://img.shields.io/badge/Google%20Gemini-1.5%20Flash-orange?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🎯 What It Does

Upload your resume PDF and paste a job description — the app uses **Google Gemini 1.5 Flash** to:

- 📊 Give you an **ATS match score** (0–100)
- ✅ Show **matched skills** between your resume and the job
- ❌ Highlight **missing skills** you should add
- 💪 Identify your **top strengths** for the role
- 🔧 Give **actionable improvements**
- 🔑 Suggest **ATS keywords** to include
- ✍️ Rewrite your **professional summary** for the role

---

## 🚀 Demo

> Upload resume → Paste JD → Get instant ATS analysis

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web UI |
| Google Gemini 1.5 Flash | AI analysis engine |
| pdfplumber | PDF text extraction |

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/ats-resume-analyzer.git
cd ats-resume-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get your free Gemini API key
Go to [aistudio.google.com](https://aistudio.google.com) → Sign in → Get API Key (it's free!)

### 4. Run the app
```bash
streamlit run app.py
```

### 5. Open in browser
The app opens at `http://localhost:8501` — enter your API key in the sidebar and start analyzing!

---

## 📂 Project Structure

```
ats-resume-analyzer/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 💡 How It Works

1. **PDF Extraction** — `pdfplumber` extracts text from your uploaded resume
2. **Prompt Engineering** — A structured prompt sends both resume text and job description to Gemini
3. **JSON Response** — Gemini returns a structured JSON with score, skills, and suggestions
4. **Visualization** — Streamlit renders the results in a clean dark-themed dashboard

---

## 🔮 Future Improvements

- [ ] Support DOCX resumes
- [ ] Side-by-side resume editor
- [ ] Export analysis as PDF report
- [ ] Compare multiple job descriptions at once
- [ ] LinkedIn job scraper integration

---

## 👩‍💻 Author

**Bhavya Prem Agnes Pidithi**  
B.Tech AI & ML | Pragati Engineering College  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://linkedin.com/in/bhavya-prem-agnes-pidithi)

---

## 📄 License

MIT License — free to use and modify.
