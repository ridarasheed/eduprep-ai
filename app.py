import streamlit as st
from utils import ask_gemini
from prompts import DAILY_PLAN_PROMPT , QUIZ_PROMPT, EVALUATE_PROMPT
from prompts import CRASH_PLAN_PROMPT , NOTES_PROMPT
from datetime import datetime
from datetime import date
from pdf_utils import extract_text_from_pdf

st.set_page_config(
    page_title="EduPrep AI",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>

/* ---------- Overall App ---------- */

.main{
    padding-top:1rem;
}

/* Space between tabs */
.stTabs [data-baseweb="tab-list"]{
    gap:15px;
}

/* Normal tabs */
.stTabs [data-baseweb="tab"]{
    background:transparent !important;
    border-radius:0 !important;
    padding:12px 18px;
    font-weight:600;
}

/* Hover */
.stTabs [data-baseweb="tab"]:hover{
    background:#F5F5F5 !important;
    color:#1f4db8 !important;
}

/* Selected tab */
.stTabs [aria-selected="true"]{
    background:transparent !important;
    color:#1f4db8 !important;
    border-bottom:3px solid #1f4db8;
}


/* ---------- Buttons ---------- */

.stButton>button{
    border-radius:10px;
    font-weight:600;
    height:45px;
    width:100%;
}

/* ---------- Download Buttons ---------- */

.stDownloadButton>button{
    border-radius:10px;
    font-weight:600;
    height:42px;
}

/* ---------- Text Inputs ---------- */

.stTextInput>div>div>input{
    border-radius:8px;
}

.stTextArea textarea{
    border-radius:8px;
}

/* ---------- Selectboxes ---------- */

.stSelectbox>div>div{
    border-radius:8px;
}

/* ---------- Sliders ---------- */

.stSlider{
    padding-top:10px;
}

/* ---------- Sidebar ---------- */

section[data-testid="stSidebar"]{
    border-right:1px solid #EAEAEA;
}

/* ---------- Success / Warning ---------- */

.stAlert{
    border-radius:10px;
}

/* ---------- Expanders ---------- */

.streamlit-expanderHeader{
    font-weight:600;
}

</style>
""", unsafe_allow_html=True)


st.title("🎓 EduPrep AI")
st.subheader("AI Powered Study Assistant")
st.markdown("""
Generate study plans, summarize notes, test yourself with quizzes, and track your progress—all in one place.
""")

planner_tab, notes_tab, quiz_tab, evaluate_tab = st.tabs(
    [
        " 📅 Study Planner ",
        " 📝 Notes ",
        " 🧠 Quiz Generator ",
        " 📊 Results "
    ]
)
with st.sidebar:

    st.title("🎓 EduPrep AI")

    st.markdown("---")

    st.write("🎯 Personalized Study Planner")
    st.write("📄 PDF Notes Summarizer")
    st.write("🧠 AI Quiz Generator")
    st.write("📊 Performance Evaluation")

    st.markdown("---")

    st.caption("Built with Streamlit and Google's Gemini API.")

with planner_tab:

    st.header("📅 Personalized Study Planner")
    st.caption("Create a customized study schedule based on your syllabus, exam date, and study preferences.")

    subject = st.text_input("Subject")

    syllabus = st.text_area(
        "Paste your syllabus/topics"
    )

    exam_date = st.date_input("📅Exam Date")
    exam_time = st.time_input("Exam Time")

    exam_datetime = datetime.combine(exam_date, exam_time)

    current_datetime = datetime.now()

    hours_left = (exam_datetime - current_datetime).total_seconds() / 3600

    today = date.today()

    days_left = (exam_date - today).days

    study_hours = st.slider(
        "⏳ How many hours can you realistically study each day?",
        1,
        12,
        3
    )

    study_period = st.selectbox(
        "🕒 When do you usually prefer to study?",
        [
            "🌅 Morning (5 AM – 11 AM)",
            "☀️ Afternoon (12 PM – 4 PM)",
            "🌇 Evening (5 PM – 8 PM)",
            "🌙 Night (8 PM onwards)",
            "🔄 Flexible"
        ]
    )

    study_style = st.selectbox(
        "📚 Preferred study style",
        [
            "📖 Long focused sessions",
            "⚡ Short sessions with frequent breaks",
            "🎯 Mixed"
        ]
    )

    if st.button("Generate Study Plan"):

        if hours_left <= 0:
            st.error("Please select a future exam date and time.")

        if hours_left <= 24:

            prompt = CRASH_PLAN_PROMPT.format(
                subject=subject,
                syllabus=syllabus,
                hours_left=hours_left
            )

        else:

            prompt = DAILY_PLAN_PROMPT.format(
                subject=subject,
                syllabus=syllabus,
                exam_date=exam_date,
                today=today,
                days_left=days_left,
                study_hours=study_hours,
                study_period=study_period,
                study_style=study_style
            )
        with st.spinner("Generating Your Study Plan..."):
            response = ask_gemini(prompt)
            st.session_state.study_plan = response
            st.markdown(response)

            st.download_button(
                "📥 Download Study Plan",
                response,
                file_name="EduPrep_Study_Plan.md",
                mime="text/markdown"
            )

with notes_tab:

    st.header("📝 AI Notes Summarizer")

    uploaded_file = st.file_uploader(
        "Upload your study notes (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        pdf_text = extract_text_from_pdf(uploaded_file)
        if not pdf_text.strip():

            st.error("Couldn't extract text from this PDF.")

            st.stop()

        st.success("PDF uploaded successfully!")

        summary_type = st.selectbox(
            "Summary Length",
            ["Short", "Medium", "Detailed"]
        )

        if st.button("Generate Summary"):

            prompt = NOTES_PROMPT.format(
                notes=pdf_text,
                level=summary_type
            )

            with st.spinner("Summarizing Your Notes..."):
                summary = ask_gemini(prompt)

                st.session_state.summary = summary

                st.markdown(summary)

                st.download_button(
                    "📥 Download Summary",
                    summary,
                    "EduPrep_Summary.txt"
                )


with quiz_tab:

    st.header("🧠 AI Quiz Generator")

    if "summary" not in st.session_state:

        st.warning("Please upload a PDF and generate a summary first.")

    else:

        difficulty = st.selectbox(
            "Difficulty",
            ["Easy", "Medium", "Hard"]
        )

        num_questions = st.slider(
            "Number of Questions",
            5,
            20,
            10
        )

        if st.button("Generate Quiz"):

            prompt = QUIZ_PROMPT.format(
                topic=st.session_state.summary,
                difficulty=difficulty,
                num_questions=num_questions
            )

            with st.spinner("Generating Quiz Questions..."):

                quiz = ask_gemini(prompt)

            st.session_state.quiz = quiz

        if "quiz" in st.session_state:

            st.markdown(st.session_state.quiz)

            st.markdown("---")

            answers = st.text_area(
                "✍ Write your answers here",
                key="quiz_answers",
                height=250,
                placeholder="""
1.
2.
3.
4.
5.
"""
            )
        
            if st.button("Submit"):

                evaluation_prompt = EVALUATE_PROMPT.format(
                    quiz=st.session_state.quiz,
                    answers=answers
                )

                with st.spinner("Evaluating Your Answers..."):

                    result = ask_gemini(evaluation_prompt)
                st.session_state.result = result
                st.success("✅ Quiz evaluated successfully!")

                st.info(
                    "Your evaluation is ready!\n\n"
                    "Open the **📊Results** tab to view your score, correct answers, performance analysis, and improvement suggestions."
                )

            if st.button("🔄 Generate New Quiz"):
                del st.session_state.quiz
                del st.session_state.quiz_answers
                st.rerun()

with evaluate_tab:

    st.header("📊 Quiz Evaluation")

    if "result" in st.session_state:

        st.markdown(st.session_state.result)
        st.download_button(
            "📥 Download Evaluation",
            st.session_state.result,
            file_name="EduPrep_Quiz_Evaluation.md",
            mime="text/markdown"
        )

    else:

        st.info("Complete a quiz to see your evaluation.")

st.markdown("---")
st.caption("EduPrep AI • AI-powered Study Assistant")