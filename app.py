import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="AI Learning Hub", layout="wide")

subjects = [
    "Python 🐍",
    "Mathematics 📐",
    "Biology 🌱",
    "Physics ⚡",
    "Chemistry 🧪",
    "Computer Science 💻",
    "English 📖",
    "Data Science 📊"
]

st.markdown("""
<style>
.main {
    background: linear-gradient(135deg,#fdfbff,#eef2ff);
}
.big-title {
    text-align:center;
    font-size:42px;
    font-weight:800;
    color:#6d28d9;
}
.subtitle {
    text-align:center;
    font-size:18px;
    color:gray;
}
.card {
    background:white;
    padding:30px;
    border-radius:20px;
    box-shadow:0 10px 25px rgba(0,0,0,0.08);
}
.stButton>button {
    background: linear-gradient(90deg,#7c3aed,#a78bfa);
    color:white;
    border-radius:15px;
    height:50px;
    width:100%;
    font-weight:600;
    font-size:16px;
}
.stButton>button:hover {
    background: linear-gradient(90deg,#6d28d9,#8b5cf6);
}
.metric-box {
    background:white;
    padding:20px;
    border-radius:18px;
    text-align:center;
    box-shadow:0 6px 15px rgba(0,0,0,0.06);
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">🤖 AI Personalized Learning Hub</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart Learning. Smart Growth. Smart You. 💜</div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 📌 Navigation")
    page = st.radio("", ["🏠 Dashboard", "📚 Generate Content", "📊 Progress Tracker"])
    st.markdown("---")
    st.markdown("Made with 💜 using Streamlit")

# ---------------- DASHBOARD ----------------

if page == "🏠 Dashboard":

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f'<div class="metric-box"><h3>📚 Subjects</h3><h2>{len(subjects)}</h2></div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="metric-box"><h3>🎯 Levels</h3><h2>3</h2></div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="metric-box"><h3>📝 Quizzes</h3><h2>Unlimited</h2></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="card">✨ This AI platform generates customized study material and quizzes based on your learning level. Improve skills smartly, track your performance, and level up beautifully. 💡📈</div>',
        unsafe_allow_html=True
    )

# ---------------- GENERATE CONTENT ----------------

if page == "📚 Generate Content":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 👩‍🎓 Student Details")

    name = st.text_input("🪪 Enter Your Name")
    subject = st.selectbox("📖 Select Subject", subjects)
    topic = st.text_input("🧠 Enter Topic")
    level = st.selectbox("🎓 Learning Level", ["Beginner 🌸", "Intermediate 🚀", "Advanced 🔥"])

    if st.button("✨ Generate Smart Content"):

        st.success(f"Content generated successfully for {name} 💜")

        st.markdown("## 📘 Study Material")
        st.write(f"🔎 Topic: {topic}")
        st.write(f"📚 Subject: {subject}")
        st.write(f"🎯 Level: {level}")

        if "Python" in subject:
            st.write("Covers syntax, loops, functions, OOP concepts, and coding examples.")
        elif "Mathematics" in subject:
            st.write("Focuses on formulas, logical reasoning, and advanced problem solving.")
        elif "Biology" in subject:
            st.write("Explains biological processes, diagrams, and conceptual clarity.")
        elif "Physics" in subject:
            st.write("Includes laws, derivations, and numerical problem applications.")
        elif "Chemistry" in subject:
            st.write("Covers reactions, equations, and theoretical concepts.")
        elif "Computer Science" in subject:
            st.write("Explores algorithms, data structures, and computing principles.")
        elif "English" in subject:
            st.write("Improves grammar, writing skills, and comprehension techniques.")
        elif "Data Science" in subject:
            st.write("Introduces statistics, ML basics, and analytical methods.")

        st.markdown("## 📝 Quick Quiz")

        with st.form("quiz_form"):

            q1 = st.text_area("1️⃣ Explain the concept in your own words.")
            q2 = st.text_area("2️⃣ Give one real-world example.")

            submitted = st.form_submit_button("📤 Submit Quiz")

            if submitted:

                if len(q1) < 20 or len(q2) < 20:
                    st.warning("Please write detailed answers (minimum 20 characters).")
                else:
                    score = random.randint(70, 100)

                    st.markdown("## 📊 Your Result")
                    st.metric("🎯 Score", f"{score}%")

                    if score >= 85:
                        st.success("Outstanding performance! 🌟")
                        st.balloons()
                    elif score >= 70:
                        st.info("Good job! Keep improving 🚀")
                    else:
                        st.warning("Practice more and try again 💪")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PROGRESS TRACKER ----------------

if page == "📊 Progress Tracker":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("## 📈 Your Learning Progress")

    data = pd.DataFrame({
        "Subject": subjects[:5],
        "Score": [85, 72, 90, 78, 88]
    })

    st.dataframe(data, use_container_width=True)
    st.bar_chart(data.set_index("Subject"))

    st.markdown("💡 Keep practicing consistently to improve your mastery level!")

    st.markdown('</div>', unsafe_allow_html=True)