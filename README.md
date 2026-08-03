# 🎓 EduPrep AI

**Participant Name:** Rida Rasheed

**MUID:** ridarasheed@mulearn

---

# Project Overview

EduPrep AI is an AI-powered study assistant developed using Streamlit and Google's Gemini API. The application helps students prepare efficiently for examinations by generating personalized study plans, summarizing PDF notes, creating quizzes, and evaluating student answers.

The system adapts study schedules based on the user's available time, exam date, preferred study hours, study period, and learning style. It also provides AI-generated summaries from uploaded study materials and automatically creates quizzes for self-assessment.

---

# Chosen Use Case

**Personalized AI Study Companion**

Students often struggle with:
- Planning study schedules effectively.
- Managing large study materials.
- Revising efficiently before examinations.
- Practicing without creating their own questions.

EduPrep AI addresses these challenges by providing:
- Personalized study planning.
- AI-powered PDF summarization.
- Automatic quiz generation.
- AI-based quiz evaluation and feedback.

---

# Features

- 📅 Personalized Study Planner
- ⚡ Crash Study Planner for last-minute preparation
- 📄 PDF Notes Upload & AI Summarization
- 🧠 AI Quiz Generator
- ✅ AI Quiz Evaluation with Feedback
- 📥 Download Study Plan, Notes Summary, and Evaluation
- ☁️ Deployed using Streamlit Community Cloud

---

# AI Platform / Model Used

- **Google Gemini API**
- **Model:** Gemini 2.5 Flash Lite

Framework:
- Streamlit

Programming Language:
- Python

Libraries Used:
- google-genai
- PyMuPDF (fitz)
- python-dotenv
- Streamlit

---

# Key Observations

- AI-generated study plans can be personalized effectively using user preferences.
- PDF summarization significantly reduces revision time.
- Automatic quiz generation improves active recall.
- AI evaluation provides instant feedback, helping students identify weak areas.
- Streamlit enables rapid development and deployment of AI-powered applications.

---

# Challenges Faced

- Handling Gemini API server errors during high-demand periods.
- Parsing AI-generated quiz responses reliably.
- Managing Streamlit session state across tabs.
- Preventing quiz regeneration during page interactions.
- Deploying the application securely while protecting API keys.
- Designing prompts that consistently produce structured outputs.

---

# Future Improvements

- Support for DOCX and PPT uploads.
- Automatic quiz generation directly from uploaded PDFs without requiring summaries.
- Timer-based quiz mode.
- Progress tracking dashboard.
- User authentication and login system.
- Performance analytics across multiple quizzes.
- Flashcard generation from notes.
- Multi-language support.
- Dark/Light theme selection.
- Export summaries and evaluations as PDF files.

---

# Project Structure

```
EduPrep-AI/
│
├── app.py
├── utils.py
├── prompts.py
├── pdf_utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Installation

```bash
git clone https://github.com/ridarasheed/eduprep-ai.git
cd eduprep-ai

pip install -r requirements.txt

streamlit run app.py
```

---

# Live Demo

**Streamlit App:**
https://eduprep.streamlit.app/

---

# GitHub Repository

https://github.com/ridarasheed/eduprep-ai

---

Developed using **Google Gemini** and **Streamlit**.
