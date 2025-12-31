
# How to Test

Heres how to test my code:

The testing for my code is split into 2 main parts, the automated pytests and the manual tests.
The project includes automated tests for most of the important logic in the game. These tests make sure the program works even without any user input. Testing the overall logic itself was pretty easy as I broke up the code in many different places and even rewrote the main file for testing.

For automated testing, Open a terminal inside the project folder ---> Run the command: pytest filename(must start with test)
These tests ensure for these functions that:

deck functions: Tests all different hand possibilities to see if returned true or false, tested winner to see if the value returned was the right rank, tested get_rank which should give the corresponding rank of hand with high card at 1.

round: Tests overall game flow, including chip updates, pot calculation, and correct handling of call/raise situations.

winner: Ensures hand evaluation logic correctly determines the winning hand or tie across all poker hands.

user_bet: Verifies that user inputs for “call” or “raise” are correctly passed to game logic.

initialize_game: Confirms deck creation and starting chip totals are correct for both default and custom values.

load_high_scores: Checks that high scores are read and sorted correctly from the file.

What the automated tests cover:
    -All poker hand checking functions in deck.py (one pair, two pair, three of a kind... all to royal_flush)
    -Chip updates after the round finishes
    -Pot splitting in tie situations
    -Folding scenarios
    -Calling and raising logic as well as scenarios
    -Rounds where a player only has the blind amount (10 chips)
    -Rounds where the player doesn’t have enough chips
    -Ensuring chips are conserved for example would do: assert user_chips + comp_chips == 200

Now comes time for the manual tests on what you as the user should do to put pressure on the program to make sure it works as intended:
    Manual test 1: Going all in
    
    For this test our goal is to check the game correctly handles a full all-in raise.
    Enter any player name.
    When the game asks “Do you want to 'raise' or 'call'?” type: raise 
    When asked for the raise amount type: 90
    This is max possible raise at the start since the blind is 10 chips

    Expected Result:

    The game should accept the raise with no errors.
    Possibilities are PKDUDE or YOU win off the bat if PKDUDE calls or if he folds pot should get split
    The pot should update correctly.
    If PKDUDE folds, you automatically win the pot.
    Chip totals must still add up to 200

    Manual test 2: Calling feature

    For this test our goal is to check the game correctly handles a player trying to call
    When the game asks “Do you want to 'raise' or 'call'?” type: call
    When asked for the raise amount type: THIS WILL NOT BE PROMPTED

    Expected Result:
    The game should automatically match the blind bet.
    Winner is determined and gets the pot of 20 or split
    
    Manual test 3: Raising feature

    For this test our goal is to check the game correctly handles a player trying to raise
    When the game asks “Do you want to 'raise' or 'call'?” type: call
    When asked for the raise amount type: Any acceptable amount

    Expected Result:
    The game should have computer_analysis randomize a choice
    Winner is determined and gets the pot of whatever raised if bot calls the bet

    Manual test 4: Entering negative raise amount
    Enter any player name.
    Type “raise” and enter -10 for amount.

    Expected Result:

    The game should reject the input.
    User will be prompted again.
