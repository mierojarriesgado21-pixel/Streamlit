import streamlit as st

st.markdown("""
<style>
.stApp {
    background-color: #00FFFF;
}

h1 {
    color: #1E3A8A;
    text-align: center;
}

h2, h3 {
    color: #000000;
}

.stButton button {
    background-color: #00FFFF;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


st.title("Quiz App📝")
st.write("Answeri ang lima nko ka pangutana!")

question = [
    {
        "Question": "1. Gwapo ba si Maam Zoe T. Dacoseo",
        "Option": ["Gwapa gamay", "Gwapa Kaau", "Tama tama ra", "Dili"],
        "Answer": "Gwapa Kaau"
    },
    {
        "Question": "2. Kinsay nag patay kay Lapu lapu?",
        "Option": ["Alocard", "si Michael", "Majelan", "Layla"],
        "Answer": "Majelan"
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
        "Question": "5. Kinsa sa pinaka Gwapo sa CM nato sa IT 5",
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
            index=None,
            key=f"q{i}"
        )

        answers.append(choice)

    submit = st.form_submit_button("Submit Answer")


if submit:
    if None in answers:
        st.warning("Please answer all questions!")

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
            "Percentage": percentage,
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

    st.write("Percentage of Correct Answers")
    st.subheader("Correct Answers")
    st.progress(result["Percentage"])
    st.write(f"{result['Percentage'] * 100:.0f}% Correct")

    

    st.write("Percentage of Incorrect Answers")
    st.subheader("Incorrect Answers")
    st.progress(result["Incorrect_Percentage"])
    st.write(f"{result['Incorrect_Percentage'] * 100:.0f}% Incorrect")

    

    for i, q in enumerate(question):
        st.write(f"The Correct Answer {i + 1}: {q['Answer']}")

        if result["Answer"][i] == q["Answer"]:
            st.success("✅ Correct")
        else:
            st.error(f"❌ Your Answer: {result['Answer'][i]}")