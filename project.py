import re, random
from colorama import Fore, init
import datetime
init(autoreset=True)
destinations={
    "beaches": ["Bali", "Maldives", "Phuket"], 
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}
jokes=[
    "Why dont programmers like nature? It has too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]
def time():
    print(Fore.CYAN + "TravelBot: I can provide the current time and date. Please tell me your timezone.")
    timezone = input(Fore.YELLOW + "You: ")
    time=datetime.time(12, 30, 0)
    now=datetime.datetime.now()
    print(Fore.GREEN + f"TravelBot: The current time in {timezone} is {now.strftime('%I:%M %p')} on {now.strftime('%A, %B %d, %Y')}.")
def weather():
    print(Fore.CYAN + "TravelBot: I can provide weather updates. Please tell me the city.")
    city = input(Fore.YELLOW + "You: ")
    print(Fore.GREEN + f"TravelBot: The current weather in {city} is sunny with a chance of rain.")
def normalize_input(text):
    return re.sub(r"\s+"," ",text.strip().lower())
def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, Mountains or Cities? ")
    preference=input(Fore.YELLOW + "You: ")
    preference=normalize_input(preference)
    if preference in destinations:
        suggestion=random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}? ")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/No)")
        answer=input(Fore.YELLOW + "You: ").lower()
        if answer=="yes":
            print(Fore.GREEN + f"TravelBot: Great! Enjoy your trip to {suggestion}!")
        elif answer=="no":
            print(Fore.RED + "Travelbot: Lets try another.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()
    else:
        print(Fore.RED + "TravelBot: I am sorry, I dont have that type of destinations.")
    show_help()
def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to? ")
    location=normalize_input(input(Fore.YELLOW + "you: "))
    print(Fore.CYAN + "TravelBot: How many days? ")
    days=input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {location}: ")
    print(Fore.GREEN + "TravelBot: Pack versatile clothes")
    print(Fore.GREEN + "TravelBot: Bring chargers and adapters.")
    print(Fore.GREEN + "TravelBot: Check the weather forecast before you pack.")
def tell_joke():
    print(Fore.YELLOW + f'TravelBot: {random.choice(jokes)}.')
def show_help():
    print(Fore.MAGENTA + '\nI can: ')
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendations')")
    print(Fore.GREEN + "- Provide packing tips (say 'packing')")
    print(Fore.GREEN + "- Tell a joke (say 'joke')")
    print(Fore.GREEN + "- Provide current time (say 'time')")
    print(Fore.GREEN + "- Provide weather updates (say 'weather')")
    print(Fore.CYAN + " Type 'exit' or 'bye' to end. \n")
def chat():
    print(Fore.CYAN + "TravelBot: Hi! I am TravelBot. How can I assist you today?")
    name=input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"TravelBot: Nice to meet you, {name}!")
    show_help()
    while True:
        user_input = input(Fore.YELLOW + f"{name} ")
        user_input = normalize_input(user_input)
        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "weather" in user_input:
            weather()
        elif "time" in user_input:
            time()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Goodbye! Have a great day!")
            break
        else:
            print(Fore.RED + "TravelBot: I'm sorry, I didn't understand that.")
if __name__ == "__main__":
    chat()