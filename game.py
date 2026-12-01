# Guessing Game
#
# The computer thinks of a number between 1 and the level you choose, and you
# have to guess it. After every guess it tells you whether your guess was too
# small or too large, until you find the number.


import random


def get_positive_int(prompt):
    """Ask the user for a positive integer until they give one."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please type a positive integer.")
            continue
        if value > 0:
            return value
        print("Please type a positive integer.")


# The level of the game, that is, the biggest number you could be thinking of
level = get_positive_int("Level: ")

# The number the computer is thinking of
number = random.randint(1, level)

while True:
    guess = get_positive_int("Guess: ")

    if guess < number:
        print("Too small!")
    elif guess > number:
        print("Too large!")
    else:
        print("Just right!")
        break
