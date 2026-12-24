from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm

llm = get_llm()
parser = StrOutputParser()

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain CS and study topics clearly to a {level} learner in under 120 words.",
    ),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | parser

points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | parser
)


def run_batch_topics(topics: list[str], level: str = "college") -> list[str]:
    payload = [{"level": level, "topic": topic} for topic in topics]
    return study_chain.batch(payload)


if __name__ == "__main__":
    sample_topics = ["embeddings", "tokens", "temperature"]
    results = run_batch_topics(sample_topics, level="college")
    for topic, output in zip(sample_topics, results):
        print(f"=== {topic} ===")
        print(output)
        print()