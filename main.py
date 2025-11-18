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
    pot = 20

    user_result = user_bet(user_chips, curr_bet)
    user_choice = user_result[0]
    user_amount = user_result[1]

    if user_choice == "fold":
        print("You folded. Computer wins this round!")
        comp_chips += pot
        user_chips -= curr_bet  # lose the blind
        return [user_chips, comp_chips]

    if user_choice == "call":
        user_chips -= curr_bet
        pot += curr_bet
        print(f"{player_name} calls the bet of {curr_bet}")

    if user_choice == "raise":
        total_user_bet = curr_bet + user_amount
        user_chips -= total_user_bet
        pot += total_user_bet
        curr_bet = total_user_bet
        print(f"{player_name} raised by {user_amount}, total bet is now {curr_bet}")
    
    comp_result = computer_analyzer(comp_score, comp_chips, curr_bet)
    comp_choice = comp_result[0]
    comp_amount = comp_result[1]

    if comp_choice == "fold":
        print("PKdude folded. You win this round!")
        user_chips += pot
        return [user_chips, comp_chips]

    if comp_choice == "call":
        print(f"PKdude calls the bet of {curr_bet}")
        comp_chips -= curr_bet
        pot += curr_bet

    if comp_choice == "raise":
        print(f"PKdude raises by {comp_amount}")
        total_comp_bet = curr_bet + comp_amount
        comp_chips -= total_comp_bet
        pot += total_comp_bet

    print(f"{player_name}'s hand is {user_hand} and is {user_hand_name}")
    print(f"PKdude's hand is {comp_hand} and is {comp_hand_name}")

    round_winner = deck.winner(player_name, user_hand, "PKdude", comp_hand)

    if len(round_winner) == 1:
        print(f"{round_winner} wins this round")
        if round_winner == player_name:
            user_chips += pot
        else:
            comp_chips += pot
    else:
        print(f"It's a tie, Both players have {round_winner[0][1]}")
        user_chips += pot // 2
        comp_chips += pot // 2

    return [user_chips, comp_chips]

def main():
    print('Welcome to Ishaans 1v1 Poker game, are you up to the challenge?')
    print('You will be playing PKdude in a best of 5 series to see whos the better player!')
    print("")
    player_name = input("Enter your name: ")
    game_init = initialize_game()

    game_deck = game_init[0]
    user_chips = game_init[1]
    comp_chips = game_init[2]

    for i in range(5):
        print("")
        print("")
        print(f"Chips: {player_name} = {user_chips}, PKdude = {comp_chips}")
        round_num = i+1

        result_of_round = round(game_deck, user_chips, comp_chips, round_num, player_name)
        
        user_chips = result_of_round[0]
        comp_chips = result_of_round[1]

        if user_chips <= 0:
            print(f"{player_name} is out of chips, PKdude wins the game! BOOOOOOO")
            break
        if comp_chips <= 0:
            print(f"PKdude is out of chips, {player_name} wins the game! YAYYYY")
            break
        if len(game_deck) < 10:
            print("Shuffling new deck...")
            game_deck = deck.make_deck()
        
        print("")
        print("")

    print("GAME OVER")
    print(f"Final chips: {player_name} = {user_chips}, PKdude = {comp_chips}")

    if user_chips > comp_chips:
        print(f"Congratulations {player_name}, you won good job!")
    elif comp_chips > user_chips:
        print("PKdude wins! Better luck next time sorry")
    else:
        print("It's a tie, good effort")

if __name__ == "__main__":
    main()