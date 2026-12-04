import random
from greetings import build_greeting

def play_guessing_game(name_of_player):
        print(build_greeting(name_of_player, "hello"))
        # Get a random interval to predict from
        min = random.choice([1, 10, 100, 1000])
        max = None
        match min:
            case 1:max = 10    
            case 10:max = 100
            case 100:max = 1000
            case 1000:max = 10000
            case _:max = 100000
        # Get a random number from the range.
        num = random.randint(min, max)
        guess = None
        while not guess:
            try:
                # Enter the guess
                guess = int(input("Guess a number between {} and {}: ".format(min, max)))
            except:
                print("You gave a wrong input.")
        # Calculate the number of guesses.
        i_guess = 1
        # Update the game for the new interval.
        while guess != num:
            try:
                if num < guess:
                    guess = int(input("Guess a number between {} and {}: ".format(min, (max:=guess))))
                else:
                    guess = int(input("Guess a number between {} and {}: ".format((min:=guess), max)))
                # Update guess
                i_guess += 1
            except:
                print("You gave a wrong input.")

        print("\nThe number was {}. You WON in {} tries!".format(num, i_guess))