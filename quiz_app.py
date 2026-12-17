import streamlit as st


st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #EAF4FF;
}

/* MAIN CONTAINER */
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* TITLE */
h1 {
    color: #123B70 !important;
    text-align: center;
    font-size: 45px !important;
    font-weight: bold !important;
}

/* FORM */
div[data-testid="stForm"] {
    background-color: white !important;
    padding: 25px !important;
    border-radius: 15px !important;
    border: 2px solid #123B70 !important;
}

/* QUESTION TEXT */
div[data-testid="stWidgetLabel"] p {
    color: #123B70 !important;
    font-size: 23px !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

/* QUESTION RADIO BOX */
div[data-testid="stRadio"] {
    background-color: white !important;
    border: 1.5px solid #333333 !important;
    border-radius: 12px !important;
    padding: 18px !important;
    margin-bottom: 18px !important;
}

/* CHOICES */
div[data-testid="stRadio"] label p {
    color: #111111 !important;
    font-size: 20px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* RADIO BUTTON */
div[data-testid="stRadio"] input {
    accent-color: #1261A0 !important;
}

/* HEADINGS */
h2, h3 {
    color: #123B70 !important;
}

/* SUBMIT BUTTON */
.stButton button,
.stFormSubmitButton button {
    background-color: #1261A0 !important;
    color: white !important;
    border: 2px solid #0A3D68 !important;
    border-radius: 10px !important;
    font-size: 18px !important;
    font-weight: bold !important;
    padding: 10px 25px !important;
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