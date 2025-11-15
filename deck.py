import random

def make_deck():
    suits = ["H", "D", "C", "S"]
    cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    deck = []
    for suit in suits:
        for card in cards:
            card_type = suit+card
            deck.append(card_type)

    random.shuffle(deck)

    return deck

def deal(deck, num_dealing=5):
    deal = []

    if num_dealing > len(deck):
        return "Not enough cards in deck"

    for i in range(num_dealing):
        deal.append(deck.pop(0))

    return deal

def high_card(deal):
    pass
        

def one_pair(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==2:
        return True
    else:
        return False
def two_pair(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==4:
        return True
    else:
        return False

def three_of_a_kind(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==6:
        return True
    else:
        return False

def four_of_a_kind(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==12:
        return True
    else:
        return False


def full_house(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==8:
        return True
    else:
        return False
    
def flush(deal):
    for card in deal:
        for matched in deal:
            if card[0]!=matched[0]:
                return False
            
    return True


def straight(deal):
    royal_values = [["J",11], ["Q",12], ["K",13], ["A",14]]
    order_royals = []
    order_final = []

    for number in deal:
        order_royals.append(number[1:])
    
    for value in order_royals:
        for royal_vals in royal_values:
            if value == royal_vals[0]:
                order_final.append(royal_vals[1])
                break
        else:
            order_final.append(int(value))

    order_final.sort()

    for i in range(len(order_final)-1):
        if order_final[i+1] - order_final[i] != 1:
            return False
    return True




def straight_flush(deal):
    if straight(deal) and flush(deal):
        return True
    else:
        return False

#write later after fixing straight & straight_flush
def royal_flush(deal):
    if flush(deal):
        royal_ranks = [10, 11, 12, 13, 14]
        order_royals = []

        for number in deal:
            order_royals.append(number[1:])

        order_final = []
        for value in order_royals:
            if value == "J":
                order_final.append(11)
            elif value == "Q":
                order_final.append(12)
            elif value == "K":
                order_final.append(13)
            elif value == "A":
                order_final.append(14)
            else:
                order_final.append(int(value)) #should be 10 for it to be true

        order_final.sort()

        if order_final == royal_ranks:
            return True
        else:
            return False


def get_hand_rank(deal):
    if royal_flush(deal):
        return ["Royal Flush", 10]
    elif straight_flush(deal):
        return ["Straight Flush", 9]
    elif four_of_a_kind(deal):
        return ["Four of a Kind", 8]
    elif full_house(deal):
        return ["Full House", 7]
    elif flush(deal):
        return ["Flush", 6]
    elif straight(deal):
        return ["Straight", 5]
    elif three_of_a_kind(deal):
        return ["Three of a Kind", 4]
    elif two_pair(deal):
        return ["Two Pair", 3]
    elif one_pair(deal):
        return ["One Pair", 2]
    else:
        return ["High Card", 1]

def winner(user_name, user_deck, comp1_name, computer_1, comp2_name, computer_2):
    user_hand_info = get_hand_rank(user_deck)
    comp1_hand_info = get_hand_rank(computer_1)
    comp2_hand_info = get_hand_rank(computer_2)

    user_hand = user_hand_info[0]
    user_score = user_hand_info[1]

    comp1_hand = comp1_hand_info[0]
    comp1_score = comp1_hand_info[1]

    comp2_hand = comp2_hand_info[0]
    comp2_score = comp2_hand_info[1]
    if user_score > comp1_score and user_score > comp2_score:
        return [user_name, user_name]
    elif comp1_score > user_score and comp1_score > comp2_score:
        return [comp1_name, comp1_name]
    elif comp2_score > user_score and comp2_score > comp1_score:
        return [comp2_name, comp2_hand]
    elif user_score == comp1_score and user_score > comp2_score:
        return [["user", user_hand], [comp1_name, comp1_hand]]
    elif user_score == comp2_score and user_score > comp1_score:
        return [["user", user_hand], [comp2_name, comp2_hand]]
    elif comp1_score == comp2_score and comp1_score > user_score:
        return [[comp1_name, comp1_hand], [comp2_name, comp2_hand]]
    elif user_score == comp1_score == comp2_score:
        return [[user_name, user_hand], [comp1_name, comp1_hand], [comp2_name, comp2_hand]]
    