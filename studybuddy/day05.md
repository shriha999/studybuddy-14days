# Day 5 — Structured Output: Flashcards and Quizzes

- Added `Flashcard`, `FlashcardSet`, `QuizQuestion`, and `QuizSet` schemas in `studybuddy/schemas.py`.
- Added `make_flashcards(topic)` and `make_quiz(topic)` in `studybuddy/chains.py` using `with_structured_output(...)` plus validation for 4 options and `correct_index` in `0..3`.
- Ran the terminal quiz via `run_day05.py`.
- Edge case / mistake noted: <write one thing the model got wrong or an awkward option/answer>.
-