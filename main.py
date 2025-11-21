import deck
from Computer_analysis import computer_analyzer

def initialize_game(starting_chips=100):
    game_deck = deck.make_deck()
    user_chips = starting_chips
    comp_chips = starting_chips
    return [game_deck, user_chips, comp_chips]

def user_bet(user_chips, current_bet):
    actions = ["raise", "call"]
    raise_amount = 0
    print(f"Your chips is {user_chips}, the current bet is {current_bet}")
    
    action = ""
    while action not in actions:
        action = input("Do you want to 'raise', or 'call'? ").lower()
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
                total_needed = current_bet + raise_amount
                if total_needed > user_chips:
                    print(f"You need {total_needed} total but only have {user_chips} chips.")
                elif raise_amount < 0:
                    print("Raise must be positive.")
                else:
                    break
    return [action, raise_amount]

def load_high_scores():
    with open("poker_results.txt", "r") as file:
        lines = file.readlines()
    
    scores_overall = []
    for line in lines:
        parts = line.strip().split(",")
        scores_overall.append(parts)
        
    for i in range(len(scores_overall)):
        for j in range(len(scores_overall) - 1):
            if int(scores_overall[j][1]) < int(scores_overall[j + 1][1]):
                temp = scores_overall[j]
                scores_overall[j] = scores_overall[j + 1]
                scores_overall[j + 1] = temp

    
    print("\n The highscores are...")
    for i in range(min(5,len(scores_overall))):
        print(scores_overall[i])

def round(game_deck, user_chips, comp_chips, round_num, player_name):
    print(f"Round {round_num} starting, deducting 10 chips for big blind buy in")
    user_hand = deck.deal(game_deck)
    comp_hand = deck.deal(game_deck)
    
    print(f"{player_name}'s hand: {user_hand}")
    user_hand_name = deck.get_hand_rank(user_hand)[0]
    user_score = deck.get_hand_rank(user_hand)[1]
    comp_hand_name = deck.get_hand_rank(comp_hand)[0]
    comp_score = deck.get_hand_rank(comp_hand)[1]
    
    #10 is blind amount
    curr_bet = 10
    if user_chips <= 0:
        print("You don't have enough for blind!")
        user_chips += curr_bet
        return [user_chips, comp_chips]
    
    if comp_chips <= 0:
        print("PKdude doesn't have enough for blind!")
        comp_chips += curr_bet
        return [user_chips, comp_chips]
    
    user_chips -= curr_bet
    comp_chips -= curr_bet
    pot = curr_bet * 2

    user_vals = user_bet(user_chips, 0)
    user_choice = user_vals[0]
    user_amount = user_vals[1]

    if user_choice == "call":
        print(f"{player_name} calls")

    if user_choice == "raise":
        if user_amount > user_chips:
            print("You cannot raise more chips than you have. Going all-in instead. Good luck...")
            user_amount = user_chips
        if user_amount> comp_chips:
            print("You cannot raise more chips than the computer has :(")
            user_amount = comp_chips
        user_chips -= user_amount
        pot += user_amount
        curr_bet = user_amount
        print(f"{player_name} raised by {user_amount}, total bet is now {curr_bet}")
 
    comp_result = computer_analyzer(comp_score, comp_chips, curr_bet)
    comp_choice = comp_result[0]
    bet_to_match = curr_bet

    if comp_choice == "fold":
        print("PKdude folded. You win this round!")
        user_chips += pot
        return [user_chips, comp_chips]

    if comp_choice == "call":
        if bet_to_match > 0:
            if bet_to_match > comp_chips:
                print("PKdude does not have enough to call and folds.")
                user_chips += pot
                return [user_chips, comp_chips]
            print(f"PKdude calls the bet of {bet_to_match}")
            comp_chips -= bet_to_match
            pot += bet_to_match
        else:
            print("PKdude checks")

    print(f"{player_name}'s hand is {user_hand} and is {user_hand_name}")
    print(f"PKdude's hand is {comp_hand} and is {comp_hand_name}")

    round_winner = deck.winner(player_name, user_hand, "PKdude", comp_hand)

    if type(round_winner) == str:
        print(f"{round_winner} wins this round")
        if round_winner == player_name:
            user_chips += pot
        else:
            comp_chips += pot
    else:
        print(f"It's a tie, Both players have {round_winner[0][1]}")
        split = pot // 2
        user_chips += split
        comp_chips += (pot - split)
    return [user_chips, comp_chips]

def main():
    print('Welcome to Ishaans 1v1 Poker game, are you up to the challenge?')
    print('You will be playing PKdude in a best of 5 series to see whos the better player!\n')
    print("This game of poker is a bit different, both players are given 5 random cards and don't share a river")
    print("PKdude will only match your bet or fold depending on what his hand is")
    print("Let's begin!")
    print("")
    player_name = input("Enter your name: ")
    game_init = initialize_game()
    print("")
    load_high_scores()
    game_deck = game_init[0]
    user_chips = game_init[1]
    comp_chips = game_init[2]

    for i in range(5):
        print("")
        print("")
        print(f"Chips: {player_name} = {user_chips}, PKdude = {comp_chips}")
        round_num = i+1

        if len(game_deck) < 10:
            game_deck[:] = deck.make_deck()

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
        file = open("poker_results.txt", "a")
        file.write(f"{player_name},{user_chips}\n")
        file.close()

    if user_chips > comp_chips:
        print(f"Congratulations {player_name}, you won good job!")
    elif comp_chips > user_chips:
        print("PKdude wins! Better luck next time sorry")
    else:
        print("It's a tie, good effort")

if __name__ == "__main__":
    main()