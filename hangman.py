import random

# List of predefined words
words = ["python", "computer", "banana", "elephant", "hangman"]

# Choose a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Display word with underscores
display = ["_"] * len(word)

# Maximum incorrect guesses
wrong_guesses = 0
max_wrong = 6

print("===== Welcome to Hangman =====")

while wrong_guesses < max_wrong and "_" in display:
    print("\nWord:", " ".join(display))
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# Game result
if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)