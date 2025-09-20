import random

def hangman():
    # some words to guess
    words = ["python", "candy", "program", "engineer", "college"]
    word = random.choice(words)

    guessed = ["_"] * len(word)
    wrong_guesses = 0
    max_wrong = 6
    tried_letters = []

    # Hangman stages (ASCII art)
    hangman_pics = [
        """
         -----
         |   |
             |
             |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
             |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
         |   |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|   |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
             |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
        /    |
             |
        =========
        """,
        """
         -----
         |   |
         O   |
        /|\\  |
        / \\  |
             |
        =========
        """,
    ]

    print("🎯 Welcome to HANGMAN 🎯")
    print("Guess the secret word... one letter at a time!\n")

    # game loop
    while wrong_guesses < max_wrong and "_" in guessed:
        print(hangman_pics[wrong_guesses])  # draw hangman
        print("Word: ", " ".join(guessed))
        print("Tried letters:", ", ".join(tried_letters))
        guess = input("👉 Your guess: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("⚠️ Please enter a single alphabet letter!\n")
            continue

        if guess in tried_letters:
            print("⚠️ You already guessed that one!\n")
            continue

        tried_letters.append(guess)

        if guess in word:
            print("✅ Nice! That letter is in the word.\n")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
        else:
            print("❌ Nope, not there.")
            wrong_guesses += 1
            print(f"Remaining chances: {max_wrong - wrong_guesses}\n")

    # end game
    print(hangman_pics[wrong_guesses])  # final hangman pic
    if "_" not in guessed:
        print("🎉 YOU WIN!! The word was:", word)
    else:
        print("💀 Game Over! The word was:", word)

# start the game
hangman()
