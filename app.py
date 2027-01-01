import streamlit as st
from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards
from studybuddy.chains import summarise_chain
from studybuddy.loaders import load_all
from studybuddy.schemas import QuizSet
from studybuddy.rag import ask_notes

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

if "quiz" not in st.session_state:
    st.session_state.quiz = None

with st.sidebar:
    st.header("Study Tools")
    topic = st.text_input("Topic or notes")
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Exam Prep"])

    col1, col2 = st.columns(2)
    explain_clicked = col1.button("Explain")
    flashcards_clicked = col2.button("Flashcards")
    summarise_clicked = st.button("Summarise my notes", use_container_width=True)

    quiz_clicked = st.button("Generate Quiz", use_container_width=True)
    clear_clicked = st.button("Clear chat", use_container_width=True)
    st.divider()
    st.subheader("Ask my notes")
    rag_question = st.text_input("Question from your notes", key="rag_question")
    ask_notes_clicked = st.button("Ask my notes", use_container_width=True)

if clear_clicked:
    st.session_state.messages = []
    st.session_state.flashcards = []
    st.session_state.quiz = None
    st.session_state["last_sources"] = []
    st.rerun()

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

if ask_notes_clicked and rag_question.strip():
    with st.spinner("Searching your notes..."):
        answer, docs = ask_notes(rag_question.strip())
    st.session_state.messages.append({"role": "user", "content": f"Ask my notes: {rag_question.strip()}"})
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.session_state["last_sources"] = docs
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

    if quiz_clicked and topic.strip():
        clean_topic = topic.strip()
        quiz_llm = get_llm().with_structured_output(QuizSet)
        quiz_data = quiz_llm.invoke(
            f"Create a 3-question multiple-choice quiz on '{clean_topic}' for {level} level. "
            "Each question must have 4 options, the exact answer, and a brief explanation."
        )
        st.session_state.quiz = quiz_data.model_dump()
        if summarise_clicked:
            docs = load_all("data")
            if not docs:
                st.warning("Add at least one PDF, TXT, or MD file to data/ first.")
            else:
                 combined = "\n\n".join(d.page_content[:4000] for d in docs[:4])
                 summary = summarise_chain.invoke({"level": level, "text": combined})
                 st.session_state.messages.append({"role": "user", "content": f"Summarise my notes ({level})"})
                 st.session_state.messages.append({"role": "assistant", "content": summary})
                 st.rerun()
        
       

    if st.session_state.flashcards:
        st.subheader("Flashcards")
        for i, card in enumerate(st.session_state.flashcards, start=1):
            question = card.get("question", f"Card {i}") if isinstance(card, dict) else f"Card {i}"
            answer = card.get("answer", card) if isinstance(card, dict) else card
            with st.expander(f"{i}. {question}"):
                st.write(answer)

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

if st.session_state.quiz:
    st.divider()
    st.subheader(f"Quiz: {st.session_state.quiz.get('topic', 'Study Check')}")
    for idx, q in enumerate(st.session_state.quiz.get("questions", []), start=1):
        options = q.get("options") or ["True", "False"]
        choice = st.radio(f"{idx}. {q['question']}", options, key=f"q_{idx}")
        if st.button(f"Check Answer {idx}", key=f"check_{idx}"):
            if choice == q.get("answer"):
                st.success("Correct!")
            else:
                st.error(f"Answer: {q.get('answer')}")
            if q.get("explanation"):
                st.caption(q["explanation"])

if prompt := st.chat_input("Ask me anything you are studying"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    reply = get_llm().invoke([SYSTEM] + st.session_state.messages).content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
    if st.session_state.get("last_sources"):
          with st.expander("Sources"):
             for d in st.session_state["last_sources"]:
                 src = d.metadata.get("source", "unknown")
                 page = d.metadata.get("page", "-")
                 st.markdown(f"**{src}** (p.{page})")
                 st.caption(d.page_content[:300])
