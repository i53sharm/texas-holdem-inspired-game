
# Test Coverage

In test coverage I will be delving deeper into the stuff I mentioned in how_to_test.md
This file shows how testing makes sure the program works correctly under normal conditions and handles unexpected cases as well

The automated tests are created to make sure the internal game logic works correctly and is reliable to all circumstances.
They were made so that they can run with pytest and cover most functions across all modules such as deck.py and main_wo_files.py

Again to run these files you must:
Open a terminal inside the project folder ---> Run the command: pytest filename(must start with test)
For example for my main.py I would test it using pytest test_main.py and it will check functions

With these functions I went into a lot of detail, having multiple test functions per function with different scenarios. I made sure to have good names for functions as if one did fail I can easily see the cause and fix the code for it.

In the file deck.py I had around 20+ functions making sure pretty much every possible scenario was covered. I added unique scenarios like changing the suits and cards to make sure no matter the card it worked. 

For testing main.py I ensured that I covered unique cases and really hard tested the round function as there was most logic there. I had over 6+ test functions just for round() and it's unique possibilities. Luckily all passed.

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

Manual Test 3: Raise a float value
    Enter your name.
    Enter a float chip amount (ex 1.2).

    Expected Result:
    Game prevents the action and asks for a valid input.

Manual Test 4: Invalid Input Text for choice
    When asked to call or raise, type random letters (xyz) or leave it blank.

    Expected Result:
    Game prompts the user again until a valid choice is entered.

Manual Test 5: Enter Non-numeric Raise
    When prompted for a raise, type letters instead of a number.

    Expected Result:
    Game rejects the input and requests a valid number.

Manual Test 6: Test high-score sorting
    Play game at least 3 times so file has 6 scores

    Expected Result:
    Top scores should be accurate and match the top 5