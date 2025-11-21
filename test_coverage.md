
# Test Coverage

In test coverage I will be delving deeper into the stuff I mentioned in how_to_test.md
This file shows how testing makes sure the program works correctly under normal conditions and handles unexpected cases as well

The automated tests are created to make sure the internal game logic works correctly and is reliable to all circumstances.
They were made so that they can run with pytest and cover most functions across all modules such as deck.py and main_wo_files.py

User tests to enter:

Manual Test 1: Negative Raise

    Enter your name.
    Type raise when prompted.

    Enter -10 for the raise amount.
    Expected Result:
    Game rejects that input and asks the user to enter a valid amount. Wont move forward until does

Manual Test 2: Raise Over Maximum

    Enter your name.

    Type raise and enter more chips than you currently have (ex 200 at the start).

    Expected Result:
    Game prevents the raise and will ask for a valid raise amount with the reason
    Chips remain unchanged.

Manual Test 3: Raise an float value

    Enter your name.

    Enter a float chip amount (ex 1.2).

    Expected Result:
    Game prevents the action and asks for a valid input.

Manual Test 4: Invalid Input Text

    When asked to call or raise, type random letters (xyz) or leave it blank.
    
    Expected Result:

    Game prompts the user again until a valid choice is entered.