import random

WORDS = [
    "python",
    "hangman",
    "computer",
    "keyboard",
    "developer",
    "function",
    "variable",
    "syntax",
    "algorithm",
    "terminal",
    "language",
    "program",
]

# ASCII-art gallows, indexed by number of wrong guesses (0-6).
STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========""",
]

MAX_WRONG = 6


def display_word(word, guessed):
    """Return the word with '_' for letters not yet guessed, space-separated."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play_round():
    """Play a single game of Hangman."""
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    while True:
        print(STAGES[wrong])
        print("\nWord:    ", display_word(word, guessed))
        print("Guessed: ", " ".join(sorted(guessed)) if guessed else "(none)")
        print("Guesses remaining:", MAX_WRONG - wrong)

        guess = input("\nGuess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("\n>> Please enter a single letter (a-z).")
            continue
        if guess in guessed:
            print(f"\n>> You already guessed '{guess}'. Try another letter.")
            continue

        guessed.add(guess)

        if guess in word:
            print(f"\n>> Good guess! '{guess}' is in the word.")
            if all(letter in guessed for letter in word):
                print("\n*** You win! The word was:", word, "***")
                return
        else:
            wrong += 1
            print(f"\n>> Sorry, '{guess}' is not in the word.")
            if wrong == MAX_WRONG:
                print(STAGES[wrong])
                print("\n*** Game over! The word was:", word, "***")
                return


def play_again():
    """Ask the player whether to play another round."""
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print(">> Please answer 'y' or 'n'.")


def main():
    print("=" * 30)
    print("   Welcome to Hangman!")
    print("=" * 30)
    while True:
        play_round()
        if not play_again():
            print("\nThanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
