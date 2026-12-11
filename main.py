from greetings import get_user_name, build_greeting
from help_menu import print_help
from calculator import parse_expression, calculate
from datetime_utils import get_current_date, get_current_time
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo

print(f"\n{'--'*19}\n  VIRTUAL AI ASSISTANT (MINI ALEXA)\n{'--'*19}\n")
name_of_user = get_user_name()
greeting = build_greeting(name_of_user)
print("\nMINI ALEXA:", end=' ')
print(greeting)
print()
while name_of_user:
    try:
        prompt = input("Enter your prompt ('help' to access help): ")
        print("\nMINI ALEXA:", end=' ')
        # Get the words from the prompt and convert to tokens with stripped whitespace and period. Covert the word to lowercase.
        prompt = prompt.split(' ')
        for ind, word in enumerate(prompt):
            word = word.rstrip().rstrip('.').lstrip().lower()
            prompt[ind] = word
        lp=len(prompt)
        # Exit the program
        if prompt[0] == 'exit' or prompt[0] == 'bye' or prompt[0] == 'quit':
            if lp == 1:print(f"Bye. See you sometime later {name_of_user}.\n");exit(0);
            else:print("Did you mean 'exit'?")
        # Print the help
        elif prompt[0] == 'help':
            if lp == 1:print_help();
            else:print("Did you mean 'help'?")
        # Calculator
        elif prompt[0] == 'calculate':
            if lp == 4:
                try:
                    pexpr = None
                    pexpr=parse_expression(*prompt[1:])
                    if pexpr is not None:
                        try:
                            value = calculate(*pexpr)
                            if value is not None:print(f"The answer is {value}.")
                        except:print("Sorry. Could not calculate.")
                except:
                    print("Sorry. Could not parse the expression.")
            else:print("Sorry. I was unable to calculate.\nTry something like 'calculate 4 / 2'")
        # Current time
        elif 'time' in prompt:print(f"Sure {name_of_user}.");print(f"The current time is {get_current_time()}.")
        # Curent date
        elif 'date' in prompt:print(f"Sure {name_of_user}.");print(f"The current date is {get_current_date()}.")
        # Get quote
        elif 'quote' in prompt:print(f"Here is a quote for you {name_of_user}.");print(get_random_quote())
        # Get joke
        elif 'joke' in prompt:print(f"Here is a joke for you {name_of_user}.");print(get_random_joke())
        # Get fact
        elif 'fact' in prompt:print(f"Here is a fact for you {name_of_user}.");print(get_random_fact())
        # Start game
        elif 'game' in prompt or 'play' in prompt:play_guessing_game(name_of_user);
        # Get recommendation based on time of day
        elif 'activity' in prompt or 'recommend' in prompt:recommend_activity();
        # Calculate the node value
        elif 'perceptron' in prompt:print("\nThe result is {}.".format(perceptron_demo(name_of_user)));
        else:print("Sorry. I was unable to understand.")
        print()
    except Exception as e:print(e);continue;

