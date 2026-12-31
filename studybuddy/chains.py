from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizQuestion, QuizSet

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


def _validate_quiz_questions(questions: list[QuizQuestion]) -> None:
    if len(questions) != 3:
        raise ValueError(f"Expected 3 questions, got {len(questions)}")
    for i, q in enumerate(questions):
        if len(q.options) != 4:
            raise ValueError(f"Question {i} must have 4 options, got {len(q.options)}")
        if not (0 <= q.correct_index <= 3):
            raise ValueError(
                f"Question {i} has invalid correct_index: {q.correct_index}"
            )


def make_flashcards(topic: str) -> FlashcardSet:
    structured_llm = get_llm().with_structured_output(FlashcardSet)
    prompt = (
        f"Create exactly 5 beginner-friendly flashcards about '{topic}'. "
        "Keep each answer to one short line."
    )
    result = structured_llm.invoke(prompt)
    if len(result.cards) != 5:
        raise ValueError(f"Expected 5 flashcards, got {len(result.cards)}")
    return result


def make_quiz(topic: str) -> QuizSet:
    structured_llm = get_llm().with_structured_output(QuizSet)
    prompt = (
        f"Create a 3-question multiple-choice quiz about '{topic}'. "
        "Each question must have 4 options and correct_index between 0 and 3."
    )
    result = structured_llm.invoke(prompt)
    _validate_quiz_questions(result.questions)
    return result


if __name__ == "__main__":
    sample_topics = ["embeddings", "tokens", "temperature"]
    results = run_batch_topics(sample_topics, level="college")
    for topic, output in zip(sample_topics, results):
        print(f"=== {topic} ===")
        print(output)
        print()
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

_summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following study material clearly for a {level} student in concise bullets:\n\n{text}"
)
summarise_chain = _summarise_prompt | get_llm() | StrOutputParser()
