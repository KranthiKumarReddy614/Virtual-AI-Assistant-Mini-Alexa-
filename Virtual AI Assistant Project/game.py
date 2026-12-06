## Create the Number Guessing Game Program
## import random library
import random
## Create Settings for the Game
LOWER_BOUND = 1
UPPER_BOUND = 20
MAX_ATTEMPTS = 5
## Build the Number Guessing Game Function
def play_guessing_game(name):
    ## Generate a random number between LOWER_BOUND and UPPER_BOUND
    secret_number = random.randint(LOWER_BOUND, UPPER_BOUND)
    print(f"\nAssistant: {name}, I'm thinking of a number between {LOWER_BOUND} and {UPPER_BOUND}.")
    print(f"You have {MAX_ATTEMPTS} tries.")
    ## Allow the user to guess the number within MAX_ATTEMPTS
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            guess = int(input(f"Attempt {attempt}: Take a guess: "))
        except ValueError:
            print("Assistant: Please enter a valid integer.")
            continue
        if not LOWER_BOUND <= guess <= UPPER_BOUND:
            print(f"Assistant: Please guess a number between {LOWER_BOUND} and {UPPER_BOUND}.")
            continue
    ## validate the guess
    if guess == secret_number:
        print(f"Assistant: Correct, {name}! ", f"You guessed it in {attempt} attempt(s).")
        return
    elif guess < secret_number:
        print("Assistant: Try a higher number.")
    else:
        print("Assistant: Try a lower number.")
# If the user fails to guess
    print(f"Assistant: Game over! The number was {secret_number}.")