import random

QUOTES = [
    "The only way to do great work is to love what you do. — Steve Jobs",
    "Believe you can and you're halfway there. — Theodore Roosevelt",
    "It always seems impossible until it's done. — Nelson Mandela",
    "Stay hungry, stay foolish. — Steve Jobs",
    "In the middle of difficulty lies opportunity. — Albert Einstein"
]

JOKES = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the computer go to the doctor? It caught a virus.",
    "Why was the math book sad? It had too many problems.",
    "What do you call fake spaghetti? An impasta!",
    "Why did the developer go broke? Because he used up all his cache."
]

FACTS = [
    "Octopuses have three hearts.",
    "Honey never spoils when stored properly.",
    "A day on Venus is longer than its year.",
    "Bananas are botanically classified as berries.",
    "Sharks existed before trees."
]

# Return a random choice from list.
def get_random_quote():return random.choice(QUOTES);
    
def get_random_joke():return random.choice(JOKES);

def get_random_fact():return random.choice(FACTS);
