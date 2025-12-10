import random

WORDS = ["python", "machine", "coding", "hangman", "developer"]

def hangman_game():
    word = random.choice(WORDS)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print("🎮 Welcome to Hangman Game!")
    print("Guess the word:")

    while attempts > 0:
        print("\nWord:", " ".join(guessed))
        print("Attempts left:", attempts)
        print("Used letters:", used_letters)

        letter = input("Enter a letter: ").lower()

        if letter in used_letters:
            print("You already used this letter!")
            continue

        used_letters.append(letter)

        if letter in word:
            print("Good job! Letter is in the word.")
            for i in range(len(word)):
                if word[i] == letter:
                    guessed[i] = letter
        else:
            print("Wrong guess!")
            attempts -= 1

        if "_" not in guessed:
            print("\n🎉 Congratulations! You guessed the word:", word)
            break

    if attempts == 0:
        print("\n❌ You lost! The word was:", word)

if __name__ == "__main__":
    hangman_game()
