import streamlit as st


st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #EAF4FF !important;
}

/* MAIN TEXT */
.stApp p {
    color: #000000 !important;
    opacity: 1 !important;
}

/* QUESTION FONT */
div[data-testid="stWidgetLabel"] p {
    color: #000000 !important;
    font-size: 23px !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

/* CHOICE FONT */
div[data-testid="stRadio"] label p {
    color: #000000 !important;
    font-size: 19px !important;
    font-weight: 500 !important;
    opacity: 1 !important;
}

/* CORRECT AND INCORRECT BOXES - WHITE */
div[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #C5D9EF !important;
    border-radius: 10px !important;
    opacity: 1 !important;
}

/* TEXT INSIDE CORRECT AND INCORRECT BOXES */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #000000 !important;
    opacity: 1 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
}

/* CORRECT ANSWERS */
h1, h2, h3, h4 {
    color: #000000 !important;
    opacity: 1 !important;
}

/* RESULT SECTION */
div[data-testid="stMarkdownContainer"] p {
    color: #000000 !important;
    opacity: 1 !important;
}

/* SUBMIT BUTTON */
.stButton button,
.stFormSubmitButton button {
    background-color: #1261A0 !important;
    color: white !important;
    border-radius: 10px !important;
    font-weight: bold !important;
}

</style>
""", unsafe_allow_html=True)






st.title("Quiz App📝")
st.markdown("Answeri ang lima nko ka pangutana")

question = [
    {
        "Question": "1. Gwapo ba si Maam Zoe?",
        "Option": ["Gwapa gamay", "Gwapa Kaau", "Tama tama ra", "Dili"],
        "Answer": "Gwapa Kaau"
    },
    {
        "Question": "2. Kinsay nag patay kay Majelan?",
        "Option": ["Alocard", "Chou", "Lapu lapu", "Layla"],
        "Answer": "Lapu lapu"
    },
    {
        "Question": "3. Unsay last gi ingon ni Rizal bago siya gi pusil?",
        "Option": ["Consummatum est", "Agay", "Shit kasakit", "Ayaw kol bata pako kol"],
        "Answer": "Consummatum est"
    },
    {
        "Question": "4. Pangbansang Isda",
        "Option": ["Telapia", "Butiti", "Bangus", "Bulad"],
        "Answer": "Bangus"
    },
    {
        "Question": "5. Kinsa ang pinaka Gwapo sa IT5?",
        "Option": ["Jericho", "Jeperzo", "Mieroj", "Ben CJ Lagumbay"],
        "Answer": "Ben CJ Lagumbay"

    }

]


with st.form("quiz"):
    answers = []

    for i, q in enumerate(question):
        st.write(q["Question"])
        
        choice = st.radio(
            "Choice your answer:",
            q["Option"],
            index = None,
            key=f"q{i}"
        )

        answers.append(choice)

    submit = st.form_submit_button("Submit Answer")


if submit:
    if None in answers:
        st.warning("Answeri kay masuko ko")

    else:
        correct = 0

        for i, q in enumerate(question):
            if answers[i] == q["Answer"]:
                correct += 1

        incorrect = len(question) - correct
        percentage = correct / len(question)
        incorrect_percentage = incorrect / len(question)

        st.session_state.result = {
            "Correct": correct,
            "Incorrect": incorrect,
            "correct_Percentage": percentage,
            "Incorrect_Percentage": incorrect_percentage,
            "Answer": answers,
        }



if "result" in st.session_state:
    result = st.session_state.result

    st.subheader("📊 Resulta sa Quiz")

    col1, col2, col3 = st.columns(3)

    col1.metric("Score", f"{result['Correct']}/5")
    col2.metric("Correct", result["Correct"])
    col3.metric("Incorrect", result["Incorrect"])

    
    st.subheader("Correct Answers:")
    st.write("Percentage of Correct Answers")
    st.progress(result["correct_Percentage"])
    st.write(f"{result['correct_Percentage'] * 100:.0f}% Correct")

    
    st.subheader("Incorrect Answers:")
    st.write("Percentage of Incorrect Answers")
    st.progress(result["Incorrect_Percentage"])
    st.write(f"{result['Incorrect_Percentage'] * 100:.0f}% Incorrect")

    st.write("-------------------------------------------------------------------")

    for i, q in enumerate(question):
        st.write(f"The Correct Answer {i + 1}: {q['Answer']}")

        if result["Answer"][i] == q["Answer"]:
            st.success("✅ Correct")
        else:
            st.error(f"❌ Your Answer: {result['Answer'][i]}")