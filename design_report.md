
# Design Report

This program is a poker style game that allows users to play against a computer in a 5 round series to see who comes out on top. 
In this program users get 5 cards each and face a showdown against my bot, PKDUDE, to see who has the better hand. 

Instead of having one massive main() function, I separated the program 
into distinct modules:

- deck.py: Handles all card-related logic (52 functions for dealing, 
  shuffling, hand evaluation)
- Computer_analysis.py: Contains AI decision-making logic
- main.py: Manages game flow and user interaction
- main_wo_files.py: Contains testable versions of game logic

The length in some functions in main.py are contributed to constantly checking and verifying user decisions. I concluded the most efficient and effective way to do this was in one semi-large function named round.

Going deeper into main_wo_files.py, testing the orignial main.py file was complicated as the reading and writing as well as user input made it hard for the pytest to work effectivley.

As a result, I concluded with Dr.Smucker that a possiblity to solve this issue is to create a new function which I copy and pasted from main.py and modified it so that the logic is the same and it returns testable values instead. This method of automated testing proved to be useful as I was able to create 16 automated tests with this.

This separation allows the testing version to accept predetermined inputs 
(forced_action, forced_amount) while the production version handles real 
user interaction.

Example from my tests:
    result = round(game_deck, 100, 100, 1, "Player", "call", 0)
    
Here, "call" and 0 are passed directly instead of getting them from user

I'm particularly proud of the poker hand ranking system in deck.py. 
I implemented detection for all 10 poker hands from High Card to Royal 
Flush. The challenge was making sure each function correctly counted card 
matches without false positives.

For example, detecting a Full House (three of a kind + pair) required 
counting exactly 8 matches, using this style of logic for one pair - full house:
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==8: # this 8 here varies depending on hand so it was easy to codeoverall
        return True