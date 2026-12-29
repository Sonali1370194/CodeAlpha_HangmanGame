
import random

# List of 5 predefined words
words = ["python", "apple", "flower", "school", "computer"]

# Select a random word
word = random.choice(words)

# Create an empty list for guessed letters
guessed = []

# Maximum incorrect attempts
attempts = 6

print("===== WELCOME TO HANGMAN GAME =====")

# Game loop
while attempts > 0:

    # Display the hidden word
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts)

    # Check if the word is completely guessed
    if "_" not in display:
        print("Congratulations! You won!")
        break

    # Take input from the player
    guess = input("Guess a letter: ").lower()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed:
        print("You already guessed this letter!")
        continue

    guessed.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

# Check losing condition
if attempts == 0:
    print("\nYou lost!")
    print("The correct word was:", word)

print("\n===== GAME OVER =====")
