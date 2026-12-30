import streamlit as st
from ai import ask_ai

TASKS = {
    "Summarise": "Summarise this in 2 simple sentences:",
    "Simplify": "Rewrite this in simple words that a 10-year-old would understand:",
    "Translate": "Translate this into {language}. Reply with only the translation:",
}

st.title("Smart Text Helper")
text = st.text_area("Paste your text", height=200)
task = st.radio("What should I do with it?", list(TASKS), horizontal=True)

language = ""
if task == "Translate":
    language = st.selectbox("Translate to", ["Hindi", "Marathi", "English"])

if st.button("Go"):
    if not text.strip():
        st.warning("Please paste some text first.")
    else:
        instruction = TASKS[task].format(language=language)
        try:
            with st.spinner("Thinking..."):
                answer = ask_ai(f"{instruction}\n\n{text}")
            st.subheader("Result")
            st.write(answer)
        except Exception as error:
            st.error(f"Something went wrong: {error}")