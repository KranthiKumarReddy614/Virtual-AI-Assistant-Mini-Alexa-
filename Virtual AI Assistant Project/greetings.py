## First Get and Welcome the user
def get_user_name():
    ## Ask the user for name
    name = input("Assistant: What is your name? ").strip()
    ## first we need to handle empty names
    if name == "":
        name = "User"
    return name
    
## create the greeting program
def build_greeting(name):
    print("=" * 50)
    print("       MINI ALEXA - VIRTUAL AI ASSISTANT")
    print("=" * 50)

    print("\nHello! I am your Mini Alexa Virtual AI Assistant.")
    print(f"Assistant: Nice to meet you, {name}!")
    print("Assistant: Type help to see the available commands.")
