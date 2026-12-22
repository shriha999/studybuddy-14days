from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain what an LLM is in 3 short lines."

personas = {
    "Patient Teacher": "You are a patient teacher for absolute beginners.",
    "Strict Examiner": "You are a strict university examiner grading answers harshly.",
    "Cricket Friend": "You are a fun friend who explains everything using cricket examples.",
}

for name, system_msg in personas.items():
    print(f"\n=== {name} (temp=0.7) ===")
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)
    reply = llm.invoke([("system", system_msg), ("human", question)])
    print(reply.content)

for temp in [0, 1]:
    print(f"\n=== Cricket Friend (temp={temp}) ===")
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=temp)
    reply = llm.invoke([("system", personas["Cricket Friend"]), ("human", question)])
    print(reply.content)