import random #random is a module imported here

# List of words
words = ["apple", "mountain", "music", "ocean", "python"]

# Pick random word from the words list
word = random.choice(words)

# Store guessed letters (given by the player)
guessed = []

# Total chances given to the player
chance = 6

while chance > 0:

    # Show current word
    show = ""

    for letter in word:
        if letter in guessed:
            show = show + letter
        else:
            show = show + "_"

    print(show)

    # Win condition (if word is guess correctly)
    if show == word:
        print("You Win!")
        break

    # User input
    guess = input("Enter one letter: ").lower()

    # Check input
    if len(guess) != 1:
        print("Enter only one letter")
        continue

    guessed.append(guess)

    # Wrong guess
    if guess not in word:
        chance = chance - 1
        print("Wrong! Chances left:", chance)

# Lose condition (when no chance is left)
if chance == 0:
    print("Game Over")
    print("Word was:", word)