from studybuddy.chains import make_flashcards, make_quiz


def run_terminal_quiz(topic: str) -> None:
    card_set = make_flashcards(topic)
    print(f"\n=== Flashcards: {card_set.topic} ===")
    for idx, card in enumerate(card_set.cards, start=1):
        print(f"{idx}. Q: {card.question}\n   A: {card.answer}")

    quiz = make_quiz(topic)
    print(f"\n=== Quiz: {quiz.topic} ===")
    score = 0

    for i, q in enumerate(quiz.questions, start=1):
        print(f"\nQ{i}: {q.question}")
        for opt_idx, opt in enumerate(q.options):
            print(f"  [{opt_idx}] {opt}")

        while True:
            raw = input("Your answer (0-3): ").strip()
            if raw in {"0", "1", "2", "3"}:
                choice = int(raw)
                break
            print("Enter a number from 0 to 3.")

        if choice == q.correct_index:
            print("Correct!")
            score += 1
        else:
            print(
                f"Wrong. Correct answer: [{q.correct_index}] {q.options[q.correct_index]}"
            )

    print(f"\nFinal Score: {score}/{len(quiz.questions)}")


if __name__ == "__main__":
    run_terminal_quiz("prompt templates")