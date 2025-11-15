import deck
from Computer_analysis import computer_analyzer

def initialize_game(starting_chips=100):
    game_deck = deck.make_deck()
    user_chips = starting_chips
    comp_chips = starting_chips
    return [game_deck, user_chips, comp_chips]

def show_hand(player_name, hand):
    print(f"{player_name}'s hand: {hand}")

def get_hand_score(hand):
    hand_name = deck.get_hand_rank(hand)[0]
    score = deck.get_hand_rank(hand)[1]
    return [hand_name, score]

def user_bet(user_chips, current_bet):
    actions = ["raise", "call", "fold"]
    raise_amount = 0
    print(f"Your chips is {user_chips}, the current bet is {current_bet}")
    
    action = ""
    while action not in actions:
        action = input("Do you want to 'raise', 'call', or 'fold'? ").lower()
        if action not in actions:
            print("Invalid action! pls try again.")

    
    if action == "raise":
        amount_str = ""
        while True:
            amount_str = input("Enter raise amount: ")
            if amount_str.isdigit():
                raise_amount = int(amount_str)
                if raise_amount > user_chips:
                    print("You don't have enough chips. Enter a smaller amount.")
                else:
                    break
            else:
                print("Enter a valid number.")

    return action, raise_amount

#now hard part comes
def round(game_deck, user_chips, comp_chips, round_num):
    pass


def main():
    print('Welcome to Ishaans 1v1 Poker game, are you up to the challenge?')
    print('You will be playing PKdude in a best of 5 series to see whos the better player!')
  