import pytest
import deck
#would be annoying to have to import EVERY function so to solve this problem use the deck. to use functions from deck.py file

def test_make_deck_unique_cards():
    the_deck = deck.make_deck()
    assert len(the_deck) == 52
    assert len(set(the_deck)) == 52
    

def test_one_pair():
    hand = ["H2", "D2", "C5", "S7", "H9"]
    assert deck.one_pair(hand) == True

def test_deal_works():
    deck = deck.make_deck()
    hand = deck.deal(deck, 5)
    assert len(hand) == 5

def test_deal_not_enough_cards():
    assert deck.deal(["H2"], 5) == "Not enough cards in deck"

def test_one_pair_true():
    hand = ["H2", "D2", "C5", "S7", "H9"]
    assert deck.one_pair(hand) == True

def test_one_pair_false():
    hand = ["H2", "D3", "C5", "S7", "H9"]
    assert deck.one_pair(hand) == False

def test_two_pair_true():
    hand = ["H2", "D2", "C5", "S5", "H9"]
    assert deck.two_pair(hand) == True

def test_two_pair_false():
    hand = ["H2", "D2", "C5", "S7", "H9"]
    assert deck.two_pair(hand) == False

def test_three_of_a_kind_true():
    hand = ["H2", "D2", "C2", "S7", "H9"]
    assert deck.three_of_a_kind(hand) == True

def test_three_of_a_kind_false():
    hand = ["H2", "D2", "C5", "S7", "H9"]
    assert deck.three_of_a_kind(hand) == False

def test_four_of_a_kind_true():
    hand = ["H2", "D2", "C2", "S2", "H9"]
    assert deck.four_of_a_kind(hand) == True

def test_four_of_a_kind_false():
    hand = ["H2", "D2", "C2", "S7", "H9"]
    assert deck.four_of_a_kind(hand) == False

def test_full_house_true():
    hand = ["H2", "D2", "C2", "S5", "H5"]
    assert deck.full_house(hand) == True

def test_full_house_false():
    hand = ["H2", "D2", "C2", "S7", "H9"]
    assert deck.full_house(hand) == False

def test_flush_true():
    hand = ["H2", "H5", "H8", "HJ", "HK"]
    assert deck.flush(hand) is True

def test_flush_false():
    hand = ["H2", "D5", "H8", "HJ", "HK"]
    assert deck.flush(hand) is False

# fix straight, straight_flush and royal_flush functions before testing

def test_get_hand_rank_pair():
    hand = ["H2", "D2", "C5", "S7", "H9"]
    assert deck.get_hand_rank(hand) == ("One Pair", 2)

def test_get_hand_rank_high_card():
    hand = ["H2", "D3", "C5", "S7", "H9"]
    assert deck.get_hand_rank(hand) == ("High Card", 1)

def test_get_hand_rank_flush():
    hand = ["H2", "H3", "H8", "HJ", "HK"]
    assert deck.get_hand_rank(hand) == ("Flush", 6)

def test_get_hand_rank_four_kind():
    hand = ["H2", "D2", "C2", "S2", "H9"]
    assert deck.get_hand_rank(hand) == ("Four of a Kind", 8)

# for winner function I dont know if I should keep in deck.py
