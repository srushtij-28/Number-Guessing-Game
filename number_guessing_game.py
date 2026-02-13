import random

print("🎯 Number Guessing Game")
print("Guess the number between 1 and 100\n")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess = input("Enter your guess: ")

    if not guess.isdigit():
        print("❌ Please enter a valid number\n")
        continue

    guess = int(guess)
    attempts += 1

    if guess < secret_number:
        print("Too low! 📉\n")
    elif guess > secret_number:
        print("Too high! 📈\n")
    else:
        print(f"🎉 Correct! You guessed it in {attempts} attempts.")
        break
