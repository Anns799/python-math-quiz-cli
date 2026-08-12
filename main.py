import random


def run_math_quiz():
    # Configure number of questions
    try:
        total_questions = int(
            input("Enter number of questions for the quiz: ")
        )
        if total_questions <= 0:
            print("Invalid input. Defaulting to 10 questions.")
            total_questions = 10
    except ValueError:
        print("Invalid input. Defaulting to 10 questions.")
        total_questions = 10

    score = 0
    operators = ["+", "-", "*"]

    # Main Quiz Loop
    for i in range(1, total_questions + 1):
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operator = random.choice(operators)

        # Calculate correct answer
        if operator == "+":
            correct_answer = num1 + num2
        elif operator == "-":
            correct_answer = num1 - num2
        else:
            correct_answer = num1 * num2

        # Display question matching exact client format: Question 1/10: 12 + 7 = ?
        print(f"\nQuestion {i}/{total_questions}: {num1} {operator} {num2} = ?")

        try:
            user_answer = int(input("User answer: "))
            if user_answer == correct_answer:
                score += 1
        except ValueError:
            pass  # Handle non-integer inputs safely

    # Final Score Summary matching client format: Final Score: 8/10
    print("\nAt the end:")
    print(f"Final Score: {score}/{total_questions}")


if __name__ == "__main__":
    run_math_quiz()
