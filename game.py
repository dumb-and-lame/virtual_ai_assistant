import random

def play_guessing_game(name_of_player):
        print(f"Hello {name_of_player}")
        min = random.choice([1, 10, 100, 1000])
        max = None
        match min:
            case 1:max = 10    
            case 10:max = 100
            case 100:max = 1000
            case 1000:max = 10000
            case _:max = 100000
        num = random.randint(min, max)
        guess = None
        while not guess:
            try:
                guess = int(input("Guess a number between {} and {}: ".format(min, max)))
            except:
                print("You gave a wrong input.")
        while guess != num:
            try:
                if num < guess:
                    guess = int(input("Guess a number between {} and {}: ".format(min, (max:=guess))))
                else:
                    guess = int(input("Guess a number between {} and {}: ".format((min:=guess), max)))
            except:
                print("You gave a wrong input.")

        print("The number was {}. You WIN!".format(num))