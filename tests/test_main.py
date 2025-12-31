import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main_wo_files import initialize_game, user_bet, round, load_high_scores
import deck

def test_initialize_game_default():
    result = initialize_game()
    assert len(result) == 3
    assert len(result[0]) == 52
    assert result[1] == 100
    assert result[2] == 100

def test_initialize_game_custom_chips():
    result = initialize_game(200)
    assert result[1] == 200
    assert result[2] == 200


def test_user_bet_call():
    result = user_bet(100, 0, "call", 0)
    action = result[0]
    amount = result[1]
    assert action == "call"
    assert amount == 0

def test_user_bet_raise_20():
    result = user_bet(100, 0, "raise", 20)
    action = result[0]
    amount = result[1]
    assert action == "raise"
    assert amount == 20

def test_user_bet_overraise_passed_through():
    result = user_bet(30, 0, "raise", 100)
    action = result[0]
    amount = result[1]
    assert action == "raise"
    assert amount == 100  # user_bet doesn't validate, round() handles it


def test_round_user_less_than_blind():
    game_deck = deck.make_deck()
    result = round(game_deck, 5, 100, 1, "Player", "call", 0)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips == 5
    assert comp_chips == 100

def test_round_user_exactly_10_chips():
    game_deck = deck.make_deck()
    result = round(game_deck, 10, 100, 1, "Player", "call", 0)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips + comp_chips == 110 
    assert user_chips >= 0  
    assert user_chips == 20 or user_chips == 10 or user_chips == 0

def test_round_comp_exactly_10_chips(): 
    game_deck = deck.make_deck()
    result = round(game_deck, 100, 10, 1, "Player", "call", 0)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips + comp_chips == 110
    assert comp_chips >= 0

def test_round_user_11_chips():
    game_deck = deck.make_deck()
    result = round(game_deck, 11, 100, 1, "Player", "call", 0)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips != 11 or comp_chips != 100

def test_round_both_call():
    game_deck = deck.make_deck()
    result = round(game_deck, 100, 100, 1, "Player", "call", 0)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips >= 0
    assert comp_chips >= 0

def test_round_both_call_chip_conserved():
    game_deck = deck.make_deck()
    result = round(game_deck, 100, 100, 1, "Player", "call", 0)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips + comp_chips == 200

def test_round_user_raise_max():
    game_deck = deck.make_deck()
    result = round(game_deck, 100, 100, 1, "Player", "raise", 20)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips + comp_chips == 200

def test_round_user_raise_more_than_has():
    game_deck = deck.make_deck()
    result = round(game_deck, 40, 100, 1, "Player", "raise", 100)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips + comp_chips == 140

def test_round_user_all_in():
    game_deck = deck.make_deck()
    result = round(game_deck, 50, 100, 1, "Player", "raise", 40)
    user_chips = result[0]
    comp_chips = result[1]
    assert user_chips + comp_chips == 150

def test_round_multiple_rounds_conservation():
    game_deck = deck.make_deck()
    result1 = round(game_deck, 100, 100, 1, "Player", "call", 0)
    assert result1[0] + result1[1] == 200
    
    result2 = round(game_deck, result1[0], result1[1], 2, "Player", "call", 0)
    assert result2[0] + result2[1] == 200
    
    result3 = round(game_deck, result2[0], result2[1], 3, "Player", "call", 0)

    assert result3[0] + result3[1] == 200

def test_load_high_scores():
    import os
    poker_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "poker_results.txt")
    with open(poker_file, "w") as f:
        f.write("Alice,150\n")
        f.write("Bob,200\n")
        f.write("Charlie,100\n")

    result = load_high_scores()
    
    assert len(result) == 3
    assert result[0] == ["Bob", "200"]
    assert result[1] == ["Alice", "150"]
    assert result[2] == ["Charlie", "100"]
