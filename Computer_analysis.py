import random

def computer_analyzer(hand_score, chips, current_bet):
    if current_bet > chips:
        return ["fold", 0]
    
    money_left = chips - current_bet
    
    if hand_score == 1:
        min_bet = 1
        max_bet = 20
        fold_percent = 76
        raise_percent = 4
    elif hand_score == 2:
        min_bet = 5
        max_bet = 30
        fold_percent = 50
        raise_percent = 10
    elif hand_score == 3:
        min_bet = 10
        max_bet = 40
        fold_percent = 0
        raise_percent = 20
    elif hand_score == 4 or hand_score == 5:
        min_bet = 20
        max_bet = 50
        fold_percent = 0
        raise_percent = 80
    elif hand_score == 6 or hand_score == 7:
        min_bet = 40
        max_bet = 70
        fold_percent = 0
        raise_percent = 100
    else:
        return ["raise", money_left]
    
    # ok rearranged this code but still needs work will finish it tomorrow
