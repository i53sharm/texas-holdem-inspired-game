import random

def computer_analyzer(hand_score, chips, current_bet):
    randomizer = []
    raise_list = []

    for i in range(1,101):
        randomizer.append(i)
    
    
    random_score = random.choice(randomizer)

    
    if hand_score == 1:
        for i in range(1, 20):
            raise_list.append(i)

        raise_amount = random.choice(raise_list)

        if random_score <= 4:
            return ["raise", raise_amount]
        elif random_score <= 20:
            return ["call", current_bet]
        else:
            return ["fold", 0]

    if hand_score == 2:
        for i in range(5, 30):  
            raise_list.append(i)
        raise_amount = random.choice(raise_list)

        if random_score <= 10:
            return ["raise", raise_amount]
        elif random_score <= 50:
            return ["call", current_bet]
        else:
            return ["fold", 0]
        
    if hand_score == 3:
        for i in range(10, 40):  

            raise_list.append(i)
        raise_amount = random.choice(raise_list)

        if random_score <= 20:
            return ["raise", raise_amount]
        else:
            return ["call", current_bet]
        
    if hand_score in [4, 5]:
        for i in range(20, 50):
            raise_list.append(i)

        raise_amount = random.choice(raise_list)

        if random_score <= 80:
            return ["raise", raise_amount]
        else:
            return ["call", current_bet]

    if hand_score in [6, 7]:

        for i in range(40, 70):
            raise_list.append(i)
        raise_amount = random.choice(raise_list)
        return ["raise", raise_amount]

    if hand_score >= 8:
        for i in range(60, 101):
            raise_list.append(i)
        raise_amount = random.choice(raise_list)
        return ["raise", raise_amount]
