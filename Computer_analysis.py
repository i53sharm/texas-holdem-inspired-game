import random

def computer_analyzer(hand_score, chips, current_bet):
    if current_bet > chips:
        return ["fold", 0]
        
    if hand_score == 1:
        fold_percent = 76
    elif hand_score == 2:
        fold_percent = 50
    elif hand_score == 3:
        fold_percent = 0
    elif hand_score == 4 or hand_score == 5:
        fold_percent = 0
    elif hand_score == 6 or hand_score == 7:
        fold_percent = 0
    else:
        return ["call", current_bet]
 
    rand_num = random.randint(1, 100)
    
    if rand_num <= fold_percent:
        return ["fold", 0]
    else:
        return ["call", current_bet]
