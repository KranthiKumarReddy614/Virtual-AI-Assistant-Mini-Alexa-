## Project Virtual AI Assistant(Mini Alexa) -- main.py
## First import Greeting functions
from greetings import get_user_name, build_greeting
from datetime_utils import display_date_time
from help_menu import print_help
from calculator import parse_expression
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
## Define the Main Function
def main():
    ## Get the User Name and Welcome the user
    user_name = get_user_name()
    build_greeting(user_name)
    display_date_time(user_name)

    ## Run until user enters the exit command
    while True:
        try:
            command = input(f"\n{user_name}: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print(f"\nAssistant: Goodbye, {user_name}!")
            break
        if not command:
            print("Assistant: Please enter a command. Type 'help' to see options.")
            continue
        normalized = command.lower()
        command_parts = normalized.split(maxsplit=1)
        command = command_parts[0]

    ## Display the help menu
        if command == "help":
            print_help(help)
    ## Display Current Date and Time
        elif command == "time":
            current_time = display_date_time(user_name)
        elif command == "date":
            current_date = display_date_time(user_name)
        ## Perform Calculations
        elif command == "calculate":
            if len(command_parts) != 2:
                print("Assistant: Use this format: calculate 12 + 8")
                continue
            try:
                result = parse_expression(command_parts[1])
                print(f"Assistant: {user_name}, "
                    f"the result is {result}.")
            except (ValueError, ZeroDivisionError) as error:
                print(f"Assistant: {error}")
    ## Display Random Quote, Joke, or Fact
        elif command == "quote":
            print(get_random_quote())
        elif command == "joke":
            print(get_random_joke())
        elif command == "fact":
            print(get_random_fact())

    ## Start the Number Guessing Game
        elif command == "game":
            play_guessing_game(user_name)

    ## Recommend an Activity and Run Perceptron Demonstration
        elif command == "recommend":
            recommend_activity()
        elif command == "perceptron":
            perceptron_demo()
    ## Exit the Assistant
        elif command in ["exit", "quit", "bye"]:
            print(f"\nAssistant: Goodbye, {user_name}! Have a great day.")
            break
    else:
        print("\nAssistant: Sorry, I didn't understand that.")
        print("Assistant: Type 'help' to see available commands.")
## Execute the Main Program
if __name__ == "__main__":
    main()