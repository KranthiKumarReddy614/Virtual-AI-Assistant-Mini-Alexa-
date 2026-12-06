# Virtual-AI-Assistant-Mini-Alexa Project
This is a beginner AI Project for Beginners in AI and it is a beginner-friendly, text-based Python console assistant and it does not have any graphical interfaces and advanced AI features
It is built entirely using python and basic AI Ideas implementation and this AI Assistant works totally offline using python standard library.
It can perform tasks like 
- Greets the user and captures their name 
- Remembers the user's name during the session.
- Displays the current date and time.
- Performs addition, subtraction, multiplication and division.
- Displays random motivational quotes.
- Displays random jokes.
- Displays random facts.
- Includes a number guessing game.
- Provides a help menu.
- Handles unknown commands.
- Exits gracefully.
- Demonstrates rule-based activity recommendation.
- Demonstrates a simplified perceptron calculation.

Program Files:
This Project is totally consisting of 9 python files including one main file, greeting file, datetime_utilis file, calculator file, content file, help file, game file, ai_concepts file
- Main file - this program consists of all functions which are needed for AI Assistant to perform tasks which are mentioned in the project documentation like greeting the user, remembering the user, displaying time and date, performing arithmetic operations like add subtract etc, displaying random quotes, jokes and facts, providing help menu, and playing guessing game, providing recommendations and performing perceptron activity
- Greeting file - in this the program is Responsible for greeting the user and capturing their name and it uses get_user function for capturing username and build_greeting function for greeting the user
- Datetime_utilis - this program is used for displaying date and time to the user separately using functions like get_current_date, get_current_time for fetching current date and time and display_date_time function for displaying the captured date and time.
- Help Menu file - this program is used for displaying the help menu for the user using print_help function
- Calculator file - this program is used for performing arithmetic operations for random inputs given by the user using functions like calculate and parse_expression for calculating and parsing user inputs
- Content file - this program is used to display the random content to the user like quotes, jokes and facts to the user randomly using random function and displays the content using show_random_content function.
- ai concepts file - this program is used to perform tasks like Rule-based activity recommendation and Simplified perceptron calculation here The perceptron is an educational demonstration, not a trained machine-learning model. this tasks are performed in the program using functions like recommend_activity and perceptron_demo functions.

AI Assistant Project Execution and Working:
Here the Virtual AI Assistant starts working mainly on executing the main.py file as when the user executes the main.py file in the terminal then the program runs in the terminal firstly it displays the welcome and greeting message to the user and after that it asks for user's name and when user types his name then the program takes the input and remembers the name until the end of the session. it prompts the user to type any random command like time,date calculate etc here whenever the user types any command in the terminal then the input is taken and while loop will be executed and after that the if and else if block will run in order to match the command with list of the command if it matches then task will be performed based on the command typed by the user and that specific program will run in the terminal and displays the output of that command and the same process will be continued until the user types the exit command and if user types any other command which does not match with the list of commands then it will display an input error and suggests the user to use the help command in the message and when user finally types the exit command then the user will get exited from the terminal displays a goodbye message to the user finally make sure before executing the main program check whether the required libraries which are generated from the other task programs are imported in the main program or not if they are not imported then the main program will not executed and you will get errors.

Requirements:
for this you need
- Python 3.x
- Visual Studio Code or another text editor (optional).
- No third-party packages required.
- No internet connection required.

Program Execution:
How to run the program - Open the project folder in VS Code 
Open the terminal and execute: python main.py
On Windows, you can also use: py main.py

Available commands:
. date - Display current date
. time - Display current time
. calculate - Perform calculations
. quote - Display motivational quote 
. joke - Tell a random joke 
. fact - Display random fact
. game - Start number guessing game 
. recommend - Recommend an activity
. perceptron - Run perceptron demonstration
. help  Display available commands
. exit - Exit assistant

AI / ML / DL Concepts:
AI - The project uses rule-based logic and keyword matching to recognize commands and generate responses.
ML - The activity recommendation feature uses the current hour to select an activity category.
DL - The perceptron demonstration illustrates:
. Inputs
. Weights
. Bias
. Weighted sum
. Activation function
. Output
This project does not train a real machine-learning model.

Limitations:
This Project is a Text-based console application only. it has 
- No voice input or output.
- No graphical user interface.
- No external APIs.
- No cloud services.
- No external datasets.
- No databases.
- No trained AI/ML/DL model.
- No persistent conversation history.
