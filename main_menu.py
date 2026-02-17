import msvcrt
import account

def greeting():
    print(f"Hello, {account.USERNAME}! Up for a round of Blackjack?")
    print("1. Play")
    print("2. View Stats")
    print("3. Exit")

def main_menu():
    while True:
        greeting()
        choice = msvcrt.getch()
        if choice == b'1':
            print("Starting a new game...")
            # Here you would call the function to start the game
            break
        elif choice == b'2':
            print("Viewing stats...")
            # Here you would call the function to view stats
            break
        elif choice == b'3':
            print("Exiting the game. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

main_menu()