import random

print("🎲 Welcome to the Number Guessing Game! 🎲")

# The computer picks a random number between 1 and 20
secret_number = random.randint(1, 20)

# Ask the user to guess
guess = None
attempts = 0

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 20: "))
    attempts += 1
    
    if guess < secret_number:
        print("Too low! 📉 Try again.")
    elif guess > secret_number:
        print("Too high! 📈 Try again.")

print(f"🎉 Congratulations! You guessed it in {attempts} tries.")
