"""
============================================================
Teddy Rodd
Morbanaa Studios
Word Scrambler
============================================================

PROGRAM DESCRIPTION:
Word Scrambler is a console-based word guessing game written
in Python. The player selects a category and must correctly
unscramble randomly shuffled words related to that topic.

Each correct guess increases the player's completed rounds.
The game continues until the player chooses to quit.

------------------------------------------------------------
GAME MODES:
- SPACE
- CHEMISTRY
- COMPUTERS
- FOOD
- ANIMALS

Each mode contains a themed word bank used during gameplay.

------------------------------------------------------------
HOW TO PLAY:
1. Select a game mode from the main menu.
2. A scrambled word will appear on screen.
3. Type your guess and press ENTER.
4. Continue guessing until correct.
5. Enter Q or QUIT at any time to exit the round.

------------------------------------------------------------
SCORING SYSTEM:
- Attempts counter tracks guesses per word.
- Rounds Passed increases after each correct word.
- Game continues until the player quits.

------------------------------------------------------------
TECHNICAL FEATURES:
- Random word selection using the random module
- Word shuffling using list manipulation
- Input validation and looping game structure
- Screen clearing for clean interface (os.system)
- Simple menu navigation system

------------------------------------------------------------
Built With:
Python 3 | Console Interface

============================================================
"""

import random
import time
import os

# Chooses a random word from a list
def get_word(game_mode_list):
    return random.choice(game_mode_list)

#Turns the word into a list then shuffles it before joining it back together and returning the scrambled word
def scramble_word(word):
    word_list = list(word)
    random.shuffle(word_list)
    shuffled_word = "".join(word_list)

    # In case the scrambled word ends up not scrambled...
    if shuffled_word == word:
        return scramble_word(word)

    return shuffled_word


def selected_game_mode():
    # Word Bank
    game_mode_options = ["SPACE","CHEMISTRY","COMPUTERS","FOOD","ANIMALS"]
    space = ["JUPITER","GALAXY","RADIATION","STAR","GRAVITY","SPACE","VACCUM","ROCKET","COSMOS","NEBULA","MERCURY","VENUS","SATURN","ASTEROID","COMET","MARS","EARTH"]
    chemistry = ["HYDROGEN","ATOMS","NEUTRONS","PROTONS","ELECTRONS","URANIUM","CHEMICAL","MOLE","CHEMISTRY"]
    computers = ["SCREEN","HARDWARE","APPS","DOWNLOAD","BROWSER","COMPUTERS","CODE","PROGRAM","UPLOAD"]
    food = ["APPLE","FOOD","ORANGE","PASTA","PIZZA","LEMON","RICE","BEANS","CORN","PATE"]
    animals = ["LION","TIGER","FISH","SNAKE","WOLF","HORSE","ZEBRA","DOG","CAT","CHICKEN","TURKEY","ANIMALS"]
    
    player_choice = ""

    # Game set up
    while player_choice not in game_mode_options:
        print("-----------------------------------------------------------------")
        print("       The Guessing Game:")
        print("-----------------------------------------------------------------\n")
        
        print("Welcome player please ENTER the game mode from the options below:")
        print("-----------------------------------------------------------------")

        for x in game_mode_options:
            print(x)

        print("-----------------------------------------------------------------")
        player_choice = input("Choose: ").upper()
        time.sleep(.5)
        os.system('cls')

        game_modes = {
            "SPACE": space,
            "CHEMISTRY": chemistry,
            "COMPUTERS": computers,
            "FOOD": food,
            "ANIMALS": animals
        }

        if player_choice in game_modes:
            return player_choice, game_modes[player_choice]
    

# Main Game Loop   
def play_game(game_mode, game_mode_list):
    running_game = True
    attempts = 0
    rounds_passed = 0

    while running_game:
        # Selects a new word each time they guess it
        word = get_word(game_mode_list)
        scrambled_word = scramble_word(word)
        player_guess = ""
        attempts = 0

        while player_guess != word:
        
            print("------------------------------")
            print("       The Guessing Game:")
            print("------------------------------")
            print(f"Hint: Think {game_mode}...")
            
            print(f"Attempts: {attempts}  ||  Rounds Passed: {rounds_passed}")
            print(f"Scrambled Word: {scrambled_word}")
            player_guess = input("Guess The Word or Enter (Q to Quit): ").upper()

            if player_guess == "Q" or player_guess == "QUIT":
                running_game = False
                player_guess = word
                play_again()
            elif player_guess == word:
                attempts += 1
                print(f"Correct! You got it in {attempts} attempts ")
                rounds_passed += 1
            else:
                attempts += 1
                print(f"Incorect!")
            time.sleep(1.5)
            os.system('cls')


# Restart Program
def play_again():
    choose = input("Do you want to return to menu? (Y/N):").upper()
    if choose == "Y" or choose == "YES":
        time.sleep(.5)
        os.system('cls')
        game_set_up()
    else:
        print("\nOkay Bye!")


# Game Set Up
def game_set_up():
    # Player will selected the game mode at the start
    game_mode = ""
    game_mode, game_mode_list = selected_game_mode()
    play_game(game_mode, game_mode_list)


# Sets the game up the first time ;)
game_set_up()

