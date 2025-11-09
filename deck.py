import random

def make_deck():
    suits = ["H", "D", "C,", "S"]
    cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    deck = []
    for suit in suits:
        for card in cards:
            card_type = suit+card
            deck.append(card_type)
            random.shuffle(deck)

    return deck

def deal(deck, num_dealing=5):
    deal =[]

    if num_dealing>len(deck):
        return "Not enough cards in deck"
    
    for i in range(5):
        deal += deck[i]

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

def three_of_a_kind(deal):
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

    #count has to be 8 because with the current logic with three of a kind count has to be 6 then with one pair count is 2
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


#fix logic with this function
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
            else:
                order_final.append(value)
