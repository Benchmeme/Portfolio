import random

# Amount of tries they get
max_tries = 1000
# how many numbers they have to guess from
# it will be 1 through this number that they have to guess
how_difficult = 100


def number_guess(a):
    tries = 0
    guess = int(input(f"Guess a number between 1 and {how_difficult}: "))
    while guess != a and tries < max_tries:
        tries += 1
        if guess < a:
            print("Too low! Try again.")
        elif guess > a:
            print("Too high! Try again.")
        guess = int(input(f"Guess a number between 1 and {how_difficult}: "))
    if guess == a:
        print(f"Congratulations! You've guessed the number {a} in {tries} tries.")
    if tries >= max_tries:
        print(f"Sorry, you've exceeded the maximum number of tries ({max_tries}). The correct number was {a}.")
        
        
    
difficulty = random.randint(1, how_difficult)
number_guess(difficulty)