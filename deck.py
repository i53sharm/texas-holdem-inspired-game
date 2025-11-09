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

def two_pair(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==2:
        return True
    else:
        return False


