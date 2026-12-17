import streamlit as st

st.markdown("""
<style>
/* Main background */
.stApp {
    background-color: #EAF4FF;
}

/* Main container */
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* Title */
h1 {
    color: #123B70 !important;
    text-align: center;
    font-size: 45px !important;
    font-weight: bold;
}

/* Subtitle */
.stApp p {
    color: #222222;
    font-size: 18px;
}

/* Questions */
.stRadio label {
    color: #111111 !important;
    font-size: 19px !important;
    font-weight: 500;
}

/* Radio button text */
.stRadio div[role="radiogroup"] label p {
    color: #111111 !important;
    font-size: 18px !important;
}

/* Form background */
div[data-testid="stForm"] {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border: 2px solid #B5D5F5;
}

/* Headings */
h2, h3 {
    color: #123B70 !important;
}

/* Submit button */
.stButton button,
.stFormSubmitButton button {
    background-color: #1261A0;
    color: white !important;
    border-radius: 10px;
    font-size: 18px;
    font-weight: bold;
    padding: 10px 25px;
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