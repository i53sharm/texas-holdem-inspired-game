import deck
from Computer_analysis import computer_analyzer

def initialize_game(starting_chips=100):
    game_deck = deck.make_deck()
    user_chips = starting_chips
    comp_chips = starting_chips
    return [game_deck, user_chips, comp_chips]

def show_hand(player_name, hand):
    print(f"{player_name}'s hand: {hand}")

def user_bet(user_chips, current_bet):
    actions = ["raise", "call", "fold"]
    raise_amount = 0
    print(f"Your chips is {user_chips}, the current bet is {current_bet}")
    
    action = ""
    while action not in actions:
        action = input("Do you want to 'raise', 'call', or 'fold'? ").lower()
        if action not in actions:
            print("Invalid action, pls try again.")

    
    if action == "raise":
        while True:
            amount_str = input("Enter raise amount: ")
            valid = True
            try:
                raise_amount = int(amount_str)
            except:
                print("Enter a valid number pls")
                valid = False
            if valid:
                if raise_amount > user_chips:
                    print("You don't have enough chips, pls enter a smaller amount.")
                else:
                    break


    return [action, raise_amount]

#now hard part comes
def round(game_deck, user_chips, comp_chips, round_num, player_name):
    print(f"Round {round_num} starting")

    user_hand = deck.deal(game_deck)
    comp_hand = deck.deal(game_deck)

    show_hand(player_name, user_hand)
    user_hand_name = deck.get_hand_rank(user_hand)[0]
    user_score = deck.get_hand_rank(user_hand)[1]
    comp_hand_name = deck.get_hand_rank(comp_hand)[0]
    comp_score = deck.get_hand_rank(comp_hand)[1]

    #10 is blind amount
    curr_bet = 10 

    user_choice = user_bet(user_chips, curr_bet)[0]
    user_amount = user_bet(user_chips, curr_bet)[1]

    if user_choice == "fold":
        print("You folded. Computer wins this round!")
        comp_chips += curr_bet
        return user_chips, comp_chips

    if user_choice == "raise":
        current_bet += user_amount
        user_chips -= user_amount
        print(f"{player_name} raised by {user_amount}, total bet is {current_bet}")
    
    comp_choice = computer_analyzer(comp_score, comp_chips, current_bet)[0]
    comp_amount = computer_analyzer(comp_score, comp_chips, current_bet)[1]

    if comp_choice == "fold":
        print("PKdude folded. You win this round!")
        user_chips += current_bet
        return user_chips, comp_chips

    if comp_choice == "raise":
        print(f"PKdude raises by {comp_amount}")
        comp_chips -= comp_amount
        current_bet += comp_amount
    
    if comp_choice == "call":
        print(f"PKdude calls the bet of {current_bet}")
        comp_chips -= current_bet


def main():
    print('Welcome to Ishaans 1v1 Poker game, are you up to the challenge?')
    print('You will be playing PKdude in a best of 5 series to see whos the better player!')
  