
# Instructions

Welcome to Ishaans Poker/Card Game!

Overview:
This is a simple poker game where you face off against PKdude (the computer opponent) in a best-of-5 series. Unlike traditional poker, both players receive their own private 5-card hands with no shared cards. Its more of a mini card game with poker logic.

firstly some things to note:
    1. Enter your player name when prompted.
        After entering your name, the top 5 high scores from previous games will be displayed

    2. You start with a 100 chips.

    3. Computer opponents also start with the same number of chips. You will be playing against 1 opponent


Each of the 5 rounds follows this type of play style:

Big Blind Payment

    Both players automatically pay 10 chips as like a blind
    This creates the initial pot of 20 chips
    If either you or PKDUDE has fewer than 10 chips, they cannot play and the game ends

Deal Phase

    You receive 5 random cards from a 52card deck
    PKdude also receives 5 random cards (which are hidden from you)
    All cards are private, meaning you won't see PKDUDE cards until showdown

Betting Phase

    You see your 5 cards and current chip counter for you and PKDUDE after the blind has been deducted
    You have two betting options:

    Call: Match the current bet (initially at 0 after the blind)
    Raise: Increase the bet by adding more chips to the pot
        You cannot raise more than your remaining chips, prompted to re-enter if so
        You cannot raise more than PKdude's remaining chips
        If you try to raise more than PKDUDE has, you'll match his all-in instead
        In the case you have 0 chips and try to raise you must enter 0 as the raise amount and winner gets the pot of 20 from blind

    PKdude will respond to your action:

    PKdude will either call by matching your bet or fold 
    PKdude will never raise, don't underestimate him though...

Showdown

    Both hands are shown and its time for the big reveal
    The program automatically evaluates each hand using standard poker hand rankings
    The player with the stronger hand wins the entire pot
    In case of a tie (same hand rank), the pot is split

Next Round

    Chips are updated
    If the deck has fewer than 10 cards remaining, a new deck is made and shuffled

Winning the Game
    The game ends after 5 rounds OR when either player runs out of chips
    The player with more chips at the end wins
    Only winners have their final chip count saved to the high scores list


