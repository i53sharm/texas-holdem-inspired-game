import deck
from Computer_analysis import computer_analyzer

def initialize_game(starting_chips=100):
    game_deck = deck.make_deck()
    user_chips = starting_chips
    comp_chips = starting_chips
    return [game_deck, user_chips, comp_chips]


def user_bet(user_chips, current_bet, forced_action, forced_amount):
    actions = ["raise", "call"]
    raise_amount = 0

    action = forced_action

    if action == "raise":
        raise_amount = forced_amount

    return [action, raise_amount]


def load_high_scores():
    import os
    poker_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "poker_results.txt")
    with open(poker_file, "r") as file:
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
    for i in range(min(5, len(scores_overall))):
        print(scores_overall[i])
    
    return scores_overall


def round(game_deck, user_chips, comp_chips, round_num, player_name,
          test_user_action, test_user_amount):

    user_hand = deck.deal(game_deck)
    comp_hand = deck.deal(game_deck)

    user_hand_name = deck.get_hand_rank(user_hand)[0]
    user_score = deck.get_hand_rank(user_hand)[1]
    comp_hand_name = deck.get_hand_rank(comp_hand)[0]
    comp_score = deck.get_hand_rank(comp_hand)[1]

    curr_bet = 10
    
    if user_chips < curr_bet:
        return [user_chips, comp_chips]
    if comp_chips < curr_bet:
        return [user_chips, comp_chips]

    user_chips -= curr_bet
    comp_chips -= curr_bet
    pot = curr_bet * 2


    user_vals = user_bet(user_chips, 0, test_user_action, test_user_amount)
    user_choice = user_vals[0]
    user_amount = user_vals[1]

    if user_choice == "raise":
        if user_amount > comp_chips:
            user_amount = comp_chips
        user_chips -= user_amount
        pot += user_amount
        curr_bet = user_amount

    comp_result = computer_analyzer(comp_score, comp_chips, curr_bet, pot, user_chips, can_raise=True)
    comp_choice = comp_result[0]
    comp_amount = comp_result[1]
    bet_to_match = curr_bet

    if comp_choice == "fold":
        user_chips += pot
        return [user_chips, comp_chips]

    if comp_choice == "raise":
        # Computer raises - add raise amount to current bet
        comp_raise_amount = comp_amount
        total_comp_bet = curr_bet + comp_raise_amount
        
        # Cap to available chips
        if total_comp_bet > comp_chips:
            total_comp_bet = comp_chips
        if total_comp_bet > user_chips:
            total_comp_bet = user_chips
        
        comp_chips -= total_comp_bet
        pot += total_comp_bet
        bet_to_match = total_comp_bet
        
        # For testing, assume user calls the raise (simplified)
        if bet_to_match > user_chips:
            # User can't call, computer wins
            comp_chips += pot
            return [user_chips, comp_chips]
        
        user_chips -= bet_to_match
        pot += bet_to_match

    if comp_choice == "call":
        if bet_to_match > 0:
            if bet_to_match > comp_chips:
                user_chips += pot
                return [user_chips, comp_chips]
            comp_chips -= bet_to_match
            pot += bet_to_match

    round_winner = deck.winner(player_name, user_hand, "PKdude", comp_hand)

    if type(round_winner) == str:
        if round_winner == player_name:
            user_chips += pot
        else:
            comp_chips += pot
    else:
        split = pot // 2
        user_chips += split
        comp_chips += (pot - split)

    return [user_chips, comp_chips]
