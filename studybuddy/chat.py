from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

SYSTEM_PROMPT = (
    "You are StudyBuddy, a friendly and encouraging study helper. "
    "Explain things simply, and end each explanation with a quick question "
    "to check my understanding."
)


def chat(history, user_text, keep_last=4):
    llm = get_llm()

    history.append(HumanMessage(content=user_text))
    reply = llm.invoke(history)
    history.append(reply)

    # Keep the system message + the last few messages
    if len(history) > keep_last + 1:
        history = [history[0]] + history[-keep_last:]

    return reply.content, history


if __name__ == "__main__":
    history = [SystemMessage(content=SYSTEM_PROMPT)]
    print("StudyBuddy chat (type 'quit' to stop)")

    while True:
        user_text = input("You: ")
        if user_text.lower() in {"quit", "exit"}:
            break

        reply, history = chat(history, user_text, keep_last=4)
        print("StudyBuddy:", reply)
        print()