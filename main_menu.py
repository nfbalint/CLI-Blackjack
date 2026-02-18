import os
import msvcrt
import account
import json
import blackjack
from blackjack import main as blackjack_main 

def check_if_name_exists():
    if account.get_username() == "":
        print("Welcome to the CLI Casino!\nIt seems like you're new here.\nWhat's your name?")
        given_username = str(input("My name is "))

        with open("stats.json", "r") as file:
            data = json.load(file)
            data["name"] = given_username
        with open("stats.json", "w") as file:
            json.dump(data, file, indent=4)


def greeting():
    print(f"Hello, {account.get_username()}! Up for a round of Blackjack?")
    print("1. Play")
    print("2. View Stats")
    print("3. Exit")

def main_menu():
    
    check_if_name_exists()
    while True:
        greeting()
        menu_selection = msvcrt.getch()
        if menu_selection == b'1':
            while True:
                blackjack_main()
                play_again = input("Play again? (y/n):\n").lower()
                if play_again == "y":
                    blackjack.player_hand = []
                    blackjack.dealer_hand = []
                    pass
                else:
                    break
        elif menu_selection == b'2':
            account.print_stats()
            print()
            print("Press Q to exit stats.")
            exit_prompt = msvcrt.getch()
        elif menu_selection == b'3':
            print("Exiting the game. Goodbye!")
            break
        else:
            print("Invalid menu_selection. Please select 1, 2, or 3.")

main_menu()