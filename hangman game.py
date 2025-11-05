import random

word_list = ["apple", "tiger", "alpha", "plant", "house"]
chosen_word = random.choice(word_list)

guessed_letters = []
tries = 6
display = ["_" for _ in chosen_word]

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have 6 incorrect guesses. Let's begin!\n")


while tries > 0 and "_" in display:
    print("Word:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("You've already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        print(" Good guess!\n")
        for i, letter in enumerate(chosen_word):
            if letter == guess:
                display[i] = guess
    else:
        tries -= 1
        print(f"Wrong guess! You have {tries} tries left.\n")


if "_" not in display:
    print("Congratulations! You guessed the word:", chosen_word)
else:
    print("Game over! The word was:", chosen_word)
