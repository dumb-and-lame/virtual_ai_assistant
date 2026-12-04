import time
import random
from greetings import build_greeting

MORNING = [
    "Go for a morning walk or jog.",
    "Practice yoga or meditation.",
    "Read a book for 20 minutes.",
    "Plan your goals and tasks for the day.",
    "Eat a healthy breakfast."
]

AFTERNOON = [
    "Learn a new skill or take an online course.",
    "Work on a personal project.",
    "Listen to an educational podcast.",
    "Exercise or play an outdoor sport.",
    "Explore a new recipe and cook lunch."
]

EVENING = [
    "Go cycling or take a nature walk.",
    "Meet friends or spend time with family.",
    "Practice a hobby like painting or music.",
    "Watch an interesting documentary.",
    "Organize your room or workspace."
]

NIGHT = [
    "Read fiction or a motivational book.",
    "Write in a journal.",
    "Reflect on your day's achievements.",
    "Practice relaxation or breathing exercises.",
    "Prepare your schedule for tomorrow."
]

def recommend_activity():
    try:
        # Get the current time
        curr_time = time.localtime(time.time()).tm_hour
        # Suggest random activity based on the current hour.
        if curr_time >= 6 and curr_time < 12:print("It's morning right now. {}".format(random.choice(MORNING)))
        elif curr_time >= 12 and curr_time < 16:print("It's afternoon right now. {}".format(random.choice(AFTERNOON)))
        elif curr_time >= 16 and curr_time < 21:print("It's evening right now. {}".format(random.choice(EVENING)))
        else:print("It's night right now. {}".format(random.choice(NIGHT)))
    except:
        print("Could not recommend an activity.")

def perceptron_demo(name_of_user):
    print(build_greeting(name_of_user, 'hello'))
    # weights - [0.3, 0.74, 0.46], bias = 0.5
    weights = [0.3, 0.74, 0.46]
    bias = 0.5
    while True:
        try:
            num1 = float(input("Please enter a number: "))
            num2 = float(input("Please enter another number: "))
            num3 = float(input("Please enter one more number: "))
            # multiply weights and add bias
            return 0 if num1*weights[0]+num2*weights[1]-num3*weights[2]+bias < 0 else 1
        except:continue