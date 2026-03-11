import random

def hangman():
    words = ["python", "coding", "program", "intern", "developer"]
    word = random.choice(words)

    guessed_letters = []
    attempts = 6

    print("Welcome to Hangman Game!")
    print("You have", attempts, "incorrect guesses.\n")

    while attempts > 0:
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word.strip())

        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word correctly.")
            break

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
        elif guess in word:
            guessed_letters.append(guess)
            print("Correct guess!\n")
        else:
            guessed_letters.append(guess)
            attempts -= 1
            print("Wrong guess! Attempts left:", attempts, "\n")

    if attempts == 0:
        print("❌ Game Over! The word was:", word)


# Run the game
hangman()
