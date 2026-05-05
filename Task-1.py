"""
Hangman Game (Text-Based)
-----------------------------------
This program implements a simple Hangman game where:
- A random word is selected from a predefined list
- The user guesses one letter at a time
- Maximum 6 incorrect attempts are allowed
"""

import random  # Used to select a random word

# Predefined list of words
words = ["apple", "banana", "grapes", "mango", "orange"]

# Randomly choose a word from the list
word = random.choice(words)

# List to store letters guessed by the user
guessed_letters = []

# Maximum number of incorrect guesses allowed
attempts = 6

print(" Welcome to Hangman Game!")

# Main game loop
while attempts > 0:
    display_word = ""  # This will show guessed letters and blanks

    # Loop through each letter in the word
    for letter in word:
        if letter in guessed_letters:
            display_word += letter  # Show correctly guessed letter
        else:
            display_word += "_ "   # Show blank for unguessed letter

    print("\nWord:", display_word)

    # Check if the player has guessed the word completely
    if "_" not in display_word:
        print(" Congratulations! You guessed the word correctly.")
        break

    # Take user input for guessing a letter
    guess = input("Enter a letter: ").lower()

    # Check if the letter was already guessed
    if guess in guessed_letters:
        print("️ You already guessed this letter. Try another.")
        continue

    # Add guessed letter to the list
    guessed_letters.append(guess)

    # Check if the guessed letter is in the word
    if guess not in word:
        attempts -= 1  # Reduce attempts for wrong guess
        print(f" Incorrect guess! Attempts remaining: {attempts}")

# If user runs out of attempts
if attempts == 0:
    print(f" Game Over! The correct word was: {word}")
