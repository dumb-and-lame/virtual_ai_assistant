from greetings import get_user_name, build_greeting
from help_menu import print_help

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
        prompt = prompt.split(' ')
        for ind, word in enumerate(prompt):
            word = word.rstrip().rstrip('.').lstrip()
            prompt[ind] = word
        lp=len(prompt)
        if prompt[0] == 'exit':
            if lp == 1:exit(0);
            else:print("Did you mean 'exit'?")
        elif prompt[0] == 'help':
            if lp == 1:print_help();
            else:print("Did you mean 'help'?")
        print()
    except Exception as e:print(e);continue;

