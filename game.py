import account
import random
import time

player_hand = []
chips = account.read_chips()
dealer_hand = []
deck = []


class Player:
    def __init__(self, name, hand):
        self.name = name
        self.chips = account.read_chips()
        self.hand = hand

PLAYER = Player(account.USERNAME, player_hand)
DEALER = Player("Dealer", dealer_hand)

card_values = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'Jack': 10,
    'Queen': 10,
    'King': 10,
    'Ace': 11
}

def build_card_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
    for suit in suits:
        for rank in ranks:
            deck.append(f"{rank} of {suit}")

def place_bet():
    global chips
    while True:
        bet = input(f"You have {chips} chips. Enter your bet: ")
        if bet.isdigit() and 0 < int(bet) <= chips:
            chips -= int(bet)
            account.write_chips(chips)
            print(f"You bet {bet} chips. Remaining chips: {chips}")
            break
        else:
            print("Invalid bet. Please enter a valid bet.")
    global bet_amount
    bet_amount = int(bet)

def hit(deck, player):
    card = random.choice(deck)
    deck.remove(card)
    player.hand.append(card)

def calculate_hand_value(hand):
    value = 0
    for card in hand:
        rank = card.split()[0]
        value += card_values[rank]
    return value

def player_choice(deck):
    global chips
    while True:
        choice = input("Do you want to hit or stand? \n(h/s): \n").lower()
        if choice == 'h':
            hit(deck, PLAYER)
            print(f"You hit and get {player_hand[-1]}. Your hand value: {calculate_hand_value(player_hand)}")
            if calculate_hand_value(player_hand) > 21:
                print("You bust! Dealer wins.")
                chips -= bet_amount
                account.write_chips(chips)
                return False
        elif choice == 's':
            print("You stand. Dealer's turn.")
            return True
        else:
            print("Invalid choice. Please enter 'h' to hit or 's' to stand.")

def dealer_play(deck):
    while calculate_hand_value(dealer_hand) < calculate_hand_value(player_hand):
        hit(deck, DEALER)
        print(f"Dealer hits and gets {dealer_hand[-1]}. Dealer's hand value: {calculate_hand_value(dealer_hand)}")

def check_winner():
    global chips
    player_value = calculate_hand_value(player_hand)
    dealer_value = calculate_hand_value(dealer_hand)
    
    if player_value > 21:
        print("You bust! Dealer wins.")
        chips -= bet_amount
        account.write_chips(chips)
    elif dealer_value > 21:
        print("Dealer busts! You win.")
        chips += bet_amount*1.5
        account.write_chips(chips)
    elif player_value > dealer_value:
        print("You win!")
        chips += bet_amount*1.5
        account.write_chips(chips)
    elif player_value < dealer_value:
        print("Dealer wins!")
        chips -= bet_amount
        account.write_chips(chips)
    else:
        print("It's a tie!")
        chips += bet_amount
        account.write_chips(chips)

def main():
    
    build_card_deck()
    place_bet()

    for _ in range(2):
        hit(deck, PLAYER)
    for _ in range(2):
        hit(deck, DEALER)

    player_formatted_cards = "\n  - ".join(player_hand)
    dealer_formatted_cards = "\n  - ".join(dealer_hand)
    print(f"\nYour hand:\n  - {player_formatted_cards}\nValue: {calculate_hand_value(player_hand)}")
    print(f"\nDealer's hand:\n  - {dealer_hand[0]}\n  - [Hidden Card]\nValue: {card_values[dealer_hand[0].split()[0]]} + ?")

    if player_choice(deck):
        dealer_play(deck)
        check_winner()



if __name__ == "__main__":
    main()