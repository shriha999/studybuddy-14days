import streamlit as st
from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards

SYSTEM = {
    "role": "system",
    "content": "You are StudyBuddy, a friendly study helper.",
}

st.set_page_config(page_title="StudyBuddy", layout="wide")
st.title("StudyBuddy")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "flashcards" not in st.session_state:
    st.session_state.flashcards = []

with st.sidebar:
    st.header("Study Tools")
    topic = st.text_input("Topic or notes")
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Exam Prep"])
    col1, col2 = st.columns(2)
    explain_clicked = col1.button("Explain")
    flashcards_clicked = col2.button("Flashcards")

    if explain_clicked and topic.strip():
        clean_topic = topic.strip()
        result = study_chain.invoke({"topic": clean_topic, "level": level})
        explanation = result.content if hasattr(result, "content") else str(result)
        st.session_state.messages.append(
            {"role": "user", "content": f"Explain ({level}): {clean_topic}"}
        )
        st.session_state.messages.append(
            {"role": "assistant", "content": explanation}
        )
        st.rerun()

    if flashcards_clicked and topic.strip():
        clean_topic = topic.strip()
        cards_result = (
            make_flashcards.invoke({"topic": clean_topic, "level": level})
            if hasattr(make_flashcards, "invoke")
            else make_flashcards(clean_topic)
        )
        if hasattr(cards_result, "cards"):
            st.session_state.flashcards = [
                c.model_dump() if hasattr(c, "model_dump") else c
                for c in cards_result.cards
            ]
        elif isinstance(cards_result, list):
            st.session_state.flashcards = [
                c.model_dump() if hasattr(c, "model_dump") else c
                for c in cards_result
            ]
        else:
            st.session_state.flashcards = [cards_result]

    if st.session_state.flashcards:
        st.subheader("Flashcards")
        for i, card in enumerate(st.session_state.flashcards, start=1):
            question = card.get("question", f"Card {i}") if isinstance(card, dict) else f"Card {i}"
            answer = card.get("answer", card) if isinstance(card, dict) else card
            with st.expander(f"{i}. {question}"):
                st.write(answer)

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Ask me anything you are studying"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    reply = get_llm().invoke([SYSTEM] + st.session_state.messages).content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
