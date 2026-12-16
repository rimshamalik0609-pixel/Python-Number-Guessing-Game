
import random

secret_number = random.randint(1, 10)

print("===== NUMBER GUESSING GAME =====")

while True:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess == secret_number:
        print("Congratulations! You guessed the correct number.")
        break

    elif guess < secret_number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")
