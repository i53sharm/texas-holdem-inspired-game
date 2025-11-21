from Computer_analysis import computer_analyzer

def test_strong_hand_calls():
    vals_returned = computer_analyzer(
        hand_score=6, chips=100, current_bet=20
    )
    decision = vals_returned[0]
    amount = vals_returned[1]

    assert decision == "call"
    assert amount == 20

def test_randomness():
    vals_returned = computer_analyzer(
        hand_score=1, chips=50, current_bet=5
    )
    decision = vals_returned[0]
    amount = vals_returned[1]

    assert decision =="fold" or decision == "call"
    if decision == "fold":
        assert amount == 0
    else:
        assert amount == 5
