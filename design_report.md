# Design Report
Introduction:

This program is a poker style game that allows users to play against a computer in a 5 round series to see who comes out on top. 
In this program users get 5 cards each and face a showdown against my bot, PKDUDE, to see who has the better hand. 

I created this program because of the love I developed for poker since a kid. When I was 10, I used to play with my uncles and cousins so I was already passionate when it came to building it. Furthermore, I wanted to build a relativley big project that will deeply cover all the concepts learned in class. The logic behind this game felt like the perfect level of difficulty as it had me use concepts from all units and workout numerous different kinds of logic. For example, the top 5 display feature was implemented thanks to what I learned in class. 

This game assumes user already has surface level poker knowledge of different hands, as a result this game should be played by those with minor poker experience. 

Design:

Instead of having one massive main() function, I separated the program 
into specific modules:

- deck.py: Handles all card-related logic like shuffle, dealing, and all card hands possible
- Computer_analysis.py: Contains AI decision-making logic
- main.py: Manages game flow and user interaction
- main_wo_files.py: Contains testable versions of game logic

Now the reason for breaking the code into multiple modules and many small functions was to keep the program organized and make it easy to see where everything was happening. This way, if someone wanted to look at how I implemented the one_pair function, they could simply go to deck.py and find one_pair there.
For example user would navigate to ->deck.py -> one_pair, then they would see this:

def one_pair(deal):
    count = 0
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==2:
        return True
    else:
        return False

The backbone of the logic was in these mini functions, and even though I had one relatively large round() function that was longer than I wanted, there is a reason for it. The round() function handles many conditional branches, such as user raising vs calling, computer logic, pot handling, and more. Because all of this needed to be checked in one place, I decided the best approach was to keep it as one semi-large function called round.


Going deeper into main_wo_files.py, testing the orignial main.py file was complicated as the reading and writing as well as user input made it hard for the pytest to work effectivley. This is how I seperated my code from user input.

As a result, I concluded with Dr.Smucker that a possiblity to solve this issue is to create a new function which I copy and pasted from main.py and modified it so that the logic is the same and it returns testable values instead. This method of automated testing proved to be useful as I was able to create 16 automated tests with this.

This separation allows the testing version to accept predetermined inputs 
(forced_action, forced_amount) with return statements while the real version handles real 
user interaction.

Example from my tests:
    result = round(game_deck, 100, 100, 1, "Player", "call", 0)
    
Here, "call" and 0 are passed directly instead of getting them from user


Design Highlights:

I'm  proud of the poker hand ranking system in deck.py, this system took hours of working out the logic and is the backbone of the whole project.

I also added detection for all 10 poker hands from High Card to Royal 
Flush. The challenge was making sure each function correctly counted card 
matches without false positives.

For example, detecting a Full House (three of a kind + pair) required 
counting exactly 8 matches, using this style of logic for one pair - full house:
    for number in deal:
        for matched in deal:
            if number != matched and number[1:] == matched[1:]:
                count+=1

    if count==8: # this 8 here varies depending on hand so it was easy to code overall
        return True

This was especially hard as I couldn't use any redundant conditional code like a list of if and elif statements. 
    
One complex feature I added was making sure chips are never lost or created 
accidentally. I added several safeguards features to make sure nothing was lost:

Before/after chip checks in tests:
   assert user_chips + comp_chips == 200  

Proper tie handling to avoid losing chips on odd pots:
   split = pot // 2
   user_chips += split
   comp_chips += (pot - split)  

Blind validation before deduction:
   if user_chips < curr_bet:
       return [user_chips, comp_chips]

Going into test cases, I wrote 40+ test cases to cover many possible scenarios that could occur in the code. I am especially proud of this as I tried my best to ensure a bug free code.

I am testing numerous scenarios such as:
- Players with exactly 10 chips, in other words just the blind bet
- Players with insufficient chips
- All poker hand combinations
- Chip conservation across multiple rounds
- Tie scenarios

Areas for Improvement:

Although I am super proud of my code and what I was able to acomplish given a basic knowledge of python, I still have many areas for improvement.

For example, my computer logic really isn't that hard or complicated, there isn't much strategy involved in its decision and it's mainly random and easy to predict.

Furthermore, the user is fully in control of the game and isn't really a split of control meaning it is very easy for a user to beat the computer.

Lastly, I wish I could have made the code even more organize than it is right now. Although my deck.py function and test cases are well organized I feel like my main module is a bit messy and has too much going on in some areas. I would have loved to have the round function to be split up into numerous functions but I thought it would make more sense to have it all in one for pot tracking and overall flow.

Lessons Learned:
The lessons I gained from this assignment are really transferable and made me a better coder than I was before. This project made me use the analytical side of coding, which helped me come up with solutions for hand logic and sorting. I learned to think about edge cases before they happen so the code stays stable while I write it. I also genuinely learned how to debug properly. In class, the bugs were small and easier to track if you had enough time. In a bigger project like this, it can be harder to see where a bug starts and what causes it, so learning how to find those issues was an important thing I took away from this project.