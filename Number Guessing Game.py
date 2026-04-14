from random import randint


# Function to check answer
def check_answer(user_guess, answer, turns):
    if user_guess > answer:
        print("Too high.")
        return turns - 1
    elif user_guess < answer:
        print("Too low.")
        return turns - 1
    else:
        print(f"You got it! The answer was {answer}")
        return 0


def play_game():
    print(
        "Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100"
    )
    answer = randint(1, 100)

    # Function to set difficulty
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    turns = 10 if level == "easy" else 5
    user_guess = 0
    while user_guess != answer and turns > 0:
        print(f"You have {turns} attempts remaining to guess the number.")
        user_guess = int(input("Make a guess: "))
        turns = check_answer(user_guess, answer, turns)
    if turns == 0 and user_guess != answer:
        print(f"You've run out of guesses. The answer was {answer}. You lose!")


play_game()
