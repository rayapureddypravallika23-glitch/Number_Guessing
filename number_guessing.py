import random

secret_number = random.randint(1, 100)
max_attempts = 5

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")
print("You have", max_attempts, "attempts.\n")

for attempt in range(1, max_attempts + 1):
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess < secret_number:
        print("Too Low!\n")
    elif guess > secret_number:
        print("Too High!\n")
    else:
        print("Congratulations! You guessed the number correctly.")
        break
else:
    print("\nGame Over!")
    print("The correct number was:", secret_number)