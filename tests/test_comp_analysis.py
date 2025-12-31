import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from Computer_analysis import computer_analyzer

def test_strong_hand_calls():
    vals_returned = computer_analyzer(
        hand_score=6, chips=100, current_bet=20, pot_size=40, user_chips=100
    )
    decision = vals_returned[0]
    amount = vals_returned[1]

    assert decision == "call" or decision == "raise"
    if decision == "call":
        assert amount == 20
    else:  # raise
        assert amount > 0

def test_weak_hand_folds():
    vals_returned = computer_analyzer(
        hand_score=1, chips=50, current_bet=5, pot_size=20, user_chips=50
    )
    decision = vals_returned[0]
    amount = vals_returned[1]

    assert decision == "fold" or decision == "call"
    if decision == "fold":
        assert amount == 0
    else:
        assert amount == 5

def test_computer_can_raise():
    # Test that computer can raise with strong hands
    vals_returned = computer_analyzer(
        hand_score=10, chips=100, current_bet=0, pot_size=20, user_chips=100, can_raise=True
    )
    decision = vals_returned[0]
    amount = vals_returned[1]
    
    # With Royal Flush, should raise
    assert decision == "raise"
    assert amount > 0
