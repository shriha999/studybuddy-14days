from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="Concise study question")
    answer: str = Field(description="Clear, accurate answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="Study topic")
    cards: list[Flashcard] = Field(default_factory=list)


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(default_factory=list)
    answer: str
    explanation: str = ""


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion] = Field(default_factory=list)
