# Number Guess
#
# The computer has to guess the number you are thinking of, between 1 and 100.
# After every guess you tell it whether your number is higher or lower, and
# by always guessing the middle of the numbers that are left, it finds your
# number in at most 7 attempts.


def ask(prompt):
    """Ask the user a yes or no question until they answer one."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer yes or no.")


# The range of numbers that are still possible
low = 1
high = 100

# How many attempts we have needed
attempts = 0

while low <= high:
    # Guess the middle of the numbers that are left
    guess = (low + high) // 2
    attempts += 1

    if ask(f"Is your number {guess}? (yes/no) "):
        print(f"I got it in {attempts} attempts!")
        break
    elif ask(f"Is your number higher than {guess}? (yes/no) "):
        low = guess + 1
    else:
        high = guess - 1
