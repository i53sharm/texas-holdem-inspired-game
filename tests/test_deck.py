import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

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
    test_deck = deck.make_deck()
    hand = deck.deal(test_deck, 5)
    assert len(hand) == 5

def test_deal_not_enough_cards():
    assert deck.deal(["H2"], 5) is None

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

def test_two_pair_aces_w_kings():
    hand = ["HA", "DA", "CK", "SK", "H9"]
    assert deck.two_pair(hand) == True

def test_three_of_a_kind_w_aces():
    hand = ["HA", "DA", "CA", "S7", "H9"]
    assert deck.three_of_a_kind(hand) == True

def test_three_of_a_kind_w_four_match():
    hand = ["H2", "D2", "C2", "S2", "H9"]
    assert deck.three_of_a_kind(hand) == False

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

def test_four_of_a_kind_w_tens():
    hand = ["H10", "D10", "C10", "S10", "H9"]
    assert deck.four_of_a_kind(hand) == True

def test_four_of_a_kind_junk():
    hand = ["H2", "D3", "C5", "S7", "H9"]
    assert deck.four_of_a_kind(hand) == False

def test_full_house_true():
    hand = ["H2", "D2", "C2", "S5", "H5"]
    assert deck.full_house(hand) == True

def test_full_house_false():
    hand = ["H2", "D2", "C2", "S7", "H9"]
    assert deck.full_house(hand) == False

def test_full_house_w_different_order():
    hand = ["S5", "H5", "H2", "D2", "C2"]
    assert deck.full_house(hand) == True

def test_full_house_not_two_pair():
    hand = ["H2", "D2", "C5", "S5", "H9"]
    assert deck.full_house(hand) == False

def test_flush_true():
    hand = ["H2", "H5", "H8", "HJ", "HK"]
    assert deck.flush(hand) is True

def test_flush_false():
    hand = ["H2", "D5", "H8", "HJ", "HK"]
    assert deck.flush(hand) is False

def test_flush_w_diamonds():
    hand = ["D2", "D5", "D8", "DJ", "DK"]
    assert deck.flush(hand) == True

def test_flush_w_spades():
    hand = ["S3", "S7", "S9", "SQ", "SA"]
    assert deck.flush(hand) == True

def test_straight_low():
    hand = ["H2", "D3", "C4", "S5", "H6"]
    assert deck.straight(hand) == True

def test_straight_high():
    hand = ["H10", "DJ", "CQ", "SK", "HA"]
    assert deck.straight(hand) == True

def test_straight_false():
    hand = ["H2", "D3", "C4", "S5", "H7"]
    assert deck.straight(hand) == False

def test_straight_not_proper_order():
    hand = ["H6", "D2", "C4", "S5", "H3"]
    assert deck.straight(hand) == True

def test_straight_middle():
    hand = ["H7", "D8", "C9", "S10", "HJ"]
    assert deck.straight(hand) == True

def test_straight_face_cards():
    hand = ["H9", "D10", "CJ", "SQ", "HK"]
    assert deck.straight(hand) == True

def test_straight_flush_true():
    hand = ["H2", "H3", "H4", "H5", "H6"]
    assert deck.straight_flush(hand) == True

def test_straight_flush_not_straight():
    hand = ["H2", "H3", "H4", "H5", "H7"]
    assert deck.straight_flush(hand) == False

def test_straight_flush_not_flush():
    hand = ["H2", "D3", "H4", "H5", "H6"]
    assert deck.straight_flush(hand) == False

def test_straight_flush_high():
    hand = ["D9", "D10", "DJ", "DQ", "DK"]
    assert deck.straight_flush(hand) == True

def test_royal_flush_true():
    hand = ["H10", "HJ", "HQ", "HK", "HA"]
    assert deck.royal_flush(hand) == True

def test_royal_flush_not_royal():
    hand = ["H9", "H10", "HJ", "HQ", "HK"]
    assert deck.royal_flush(hand) == False

def test_royal_flush_not_flush():
    hand = ["H10", "HJ", "CQ", "HK", "HA"]
    assert deck.royal_flush(hand) == False

def test_royal_flush_clubs():
    hand = ["C10", "CJ", "CQ", "CK", "CA"]
    assert deck.royal_flush(hand) == True

def test_royal_flush_diamonds():
    hand = ["D10", "DJ", "DQ", "DK", "DA"]
    assert deck.royal_flush(hand) == True

def test_get_hand_rank_high_card():
    hand = ["H2", "D3", "C5", "S7", "H9"]
    assert deck.get_hand_rank(hand) == ["High Card", 1]

def test_get_hand_rank_pair():
    hand = ["H2", "D2", "C5", "S7", "H9"]
    assert deck.get_hand_rank(hand) == ["One Pair", 2]

def test_get_hand_rank_two_pair():
    hand = ["H2", "D2", "C5", "S5", "H9"]
    assert deck.get_hand_rank(hand) == ["Two Pair", 3]

def test_get_hand_rank_three_kind():
    hand = ["H2", "D2", "C2", "S7", "H9"]
    assert deck.get_hand_rank(hand) == ["Three of a Kind", 4]

def test_get_hand_rank_straight():
    hand = ["H2", "D3", "C4", "S5", "H6"]
    assert deck.get_hand_rank(hand) == ["Straight", 5]

def test_get_hand_rank_flush():
    hand = ["H2", "H5", "H8", "HJ", "HK"]
    assert deck.get_hand_rank(hand) == ["Flush", 6]

def test_get_hand_rank_full_house():
    hand = ["H2", "D2", "C2", "S5", "H5"]
    assert deck.get_hand_rank(hand) == ["Full House", 7]

def test_get_hand_rank_four_kind():
    hand = ["H2", "D2", "C2", "S2", "H9"]
    assert deck.get_hand_rank(hand) == ["Four of a Kind", 8]

def test_get_hand_rank_straight_flush():
    hand = ["H2", "H3", "H4", "H5", "H6"]
    assert deck.get_hand_rank(hand) == ["Straight Flush", 9]

def test_get_hand_rank_royal_flush():
    hand = ["H10", "HJ", "HQ", "HK", "HA"]
    assert deck.get_hand_rank(hand) == ["Royal Flush", 10]

def test_winner_user_wins():
    user_hand = ["H2", "D2", "C2", "S7", "H9"]
    comp_hand = ["H3", "D3", "C5", "S7", "H9"]
    assert deck.winner("Alice", user_hand, "Bob", comp_hand) == "Alice"

def test_winner_comp_wins():
    user_hand = ["H3", "D3", "C5", "S7", "H9"]
    comp_hand = ["H2", "D2", "C2", "S7", "H9"]
    assert deck.winner("Alice", user_hand, "Bob", comp_hand) == "Bob"

def test_winner_tie():
    user_hand = ["H2", "D2", "C5", "S7", "H9"]
    comp_hand = ["H3", "D3", "C6", "S8", "H10"]
    result = deck.winner("Alice", user_hand, "Bob", comp_hand)
    assert result == [["Alice", "One Pair"], ["Bob", "One Pair"]]
