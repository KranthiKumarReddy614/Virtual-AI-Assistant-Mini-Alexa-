## Create the Content Function
import random
## mention Motivational Quotes, Jokes and Facts
QUOTES = [
    "Great things are done by a series of small things brought together. - Vincent van Gogh",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "It always seems impossible until it's done. - Nelson Mandela",
    "The secret of getting ahead is getting started. - Mark Twain",
    "Success is the sum of small efforts, repeated day in and day out. - Robert Collier"
]
JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why was the computer cold? It left its Windows open.",
    "What is a computer's favorite snack? Microchips.",
    "Why did the function stop calling itself? It had reached its limit."
]
FACTS = [
    "A day on Venus is longer than its year.",
    "Octopuses have three hearts.",
    "Honey can remain edible for a very long time when stored properly.",
    "The human adult body has 206 bones.",
    "Bananas are berries from a botanical perspective."
]

## Get a random quote, joke, or fact
def get_random_quote():
    return random.choice(QUOTES)
def get_random_joke():
    return random.choice(JOKES)
def get_random_fact():
    return random.choice(FACTS)

## Display the random quote, joke, or fact
def show_random_content(content_type):
    joke = get_random_joke()
    quote = get_random_quote()
    fact = get_random_fact()
    if content_type == "quote":
        print(f"\nAssistant: Here's a motivational quote for you:\n{quote}")
    elif content_type == "joke":
        print(f"\nAssistant: Here's a joke for you:\n{joke}")
    elif content_type == "fact":
        print(f"\nAssistant: Here's a random fact for you:\n{fact}")
    else:
        print("\nAssistant: Sorry, I can only provide quotes, jokes, or facts.")

