import deck
from Computer_analysis import computer_analyzer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.layout import Layout
from rich.align import Align
from rich import box
import time

console = Console()

def format_card(card):
    """Format a card string into a Rich Text object with colors."""
    suit = card[0]
    rank = card[1:]
    
    # Color mapping
    suit_colors = {
        'H': 'red',      # Hearts
        'D': 'blue',    # Diamonds
        'C': 'green',   # Clubs
        'S': 'white'    # Spades
    }
    
    suit_symbols = {
        'H': '♥',
        'D': '♦',
        'C': '♣',
        'S': '♠'
    }
    
    color = suit_colors.get(suit, 'white')
    symbol = suit_symbols.get(suit, suit)
    
    text = Text(f"{rank}{symbol}", style=color)
    return text

def display_hand(hand, title="Hand", hidden=False):
    """Display a poker hand in a nice format."""
    table = Table(show_header=False, box=None, padding=(0, 1))
    
    if hidden:
        # Show face-down cards
        for _ in range(5):
            table.add_column(justify="center")
        cards = [Text("🂠", style="dim") for _ in range(5)]
        table.add_row(*cards)
    else:
        # Show actual cards
        for card in hand:
            table.add_column(justify="center")
        cards = [format_card(card) for card in hand]
        table.add_row(*cards)
    
    panel = Panel(
        Align.center(table),
        title=f"[bold]{title}[/bold]",
        border_style="blue" if not hidden else "dim",
        padding=(1, 2)
    )
    return panel

def display_game_state(player_name, user_chips, comp_chips, pot, round_num, user_hand, comp_hand_hidden=True, comp_hand=None):
    """Display the current game state in a clean layout."""
    console.clear()
    
    # Header
    header = Panel(
        Align.center(f"[bold bright_white]🎰 Round {round_num} 🎰[/bold bright_white]"),
        border_style="bright_white",
        box=box.DOUBLE
    )
    console.print(header)
    console.print()
    
    # Player chips table
    chips_table = Table(show_header=True, box=box.ROUNDED, header_style="bold magenta")
    chips_table.add_column("Player", style="cyan", width=20)
    chips_table.add_column("Chips", justify="right", style="yellow", width=15)
    chips_table.add_row(player_name, f"[bold green]{user_chips}[/bold green]")
    chips_table.add_row("PKdude", f"[bold green]{comp_chips}[/bold green]")
    
    # Pot display
    pot_display = Panel(
        Align.center(f"[bold yellow]💰 POT: {pot} 💰[/bold yellow]"),
        border_style="yellow",
        box=box.ROUNDED
    )
    
    # Layout for chips and pot
    info_table = Table.grid(padding=1)
    info_table.add_column(justify="left")
    info_table.add_column(justify="center")
    info_table.add_row(chips_table, pot_display)
    
    console.print(info_table)
    console.print()
    
    # Hands display
    hands_layout = Table.grid(padding=2)
    hands_layout.add_column(justify="center")
    hands_layout.add_column(justify="center")
    
    user_panel = display_hand(user_hand, f"{player_name}'s Hand")
    comp_panel = display_hand(comp_hand if comp_hand else [], "PKdude's Hand", hidden=comp_hand_hidden)
    
    hands_layout.add_row(user_panel, comp_panel)
    console.print(hands_layout)
    console.print()

def display_hand_rank(hand, player_name):
    """Display hand rank in a styled format."""
    rank_info = deck.get_hand_rank(hand)
    rank_name = rank_info[0]
    rank_score = rank_info[1]
    
    # Color based on hand strength
    if rank_score >= 9:
        color = "bright_red"
    elif rank_score >= 7:
        color = "bright_yellow"
    elif rank_score >= 5:
        color = "cyan"
    elif rank_score >= 3:
        color = "green"
    else:
        color = "white"
    
    return f"[{color}]{rank_name}[/{color}]"

def initialize_game(starting_chips=100):
    game_deck = deck.make_deck()
    user_chips = starting_chips
    comp_chips = starting_chips
    return [game_deck, user_chips, comp_chips]

def user_bet(user_chips, current_bet, pot):
    """Get user's betting action with Rich UI."""
    console.print()
    
    # Betting info panel
    info_panel = Panel(
        f"[bold cyan]Your Chips:[/bold cyan] [green]{user_chips}[/green]\n"
        f"[bold cyan]Current Bet to Match:[/bold cyan] [yellow]{current_bet}[/yellow]\n"
        f"[bold cyan]Pot:[/bold cyan] [yellow]{pot}[/yellow]",
        title="[bold]Betting Information[/bold]",
        border_style="cyan",
        box=box.ROUNDED
    )
    console.print(info_panel)
    console.print()
    
    actions = ["raise", "call", "quit", "exit", "q"]
    raise_amount = 0
    
    # Get action choice
    action = ""
    while action not in actions:
        action = console.input("[bold green]Do you want to [yellow]'raise'[/yellow], [yellow]'call'[/yellow], or [yellow]'quit'[/yellow]? [/bold green]").lower().strip()
        if action not in actions:
            console.print("[red]❌ Invalid action, please try again.[/red]")
            console.print()
    
    # Check for exit
    if action in ["quit", "exit", "q"]:
        return ["quit", 0]

    # If raising, get and validate raise amount
    if action == "raise":
        while True:
            console.print()
            amount_str = console.input("[bold green]Enter raise amount: [/bold green]").strip()
            valid = True
            try:
                raise_amount = int(amount_str)
            except ValueError:
                console.print("[red]❌ Please enter a valid number.[/red]")
                valid = False
                continue
            
            if not valid:
                continue
                
            # Validate raise amount
            if raise_amount < 0:
                console.print("[red]❌ Raise amount must be positive or zero.[/red]")
                continue
            
            # Check if user has enough chips for the raise
            if raise_amount > user_chips:
                console.print(f"[red]❌ You only have {user_chips} chips but tried to raise {raise_amount}.[/red]")
                console.print(f"[yellow]💡 Maximum raise is {user_chips} chips.[/yellow]")
                continue
            
            # All validations passed
            break
    
    return [action, raise_amount]

def load_high_scores():
    """Load and display high scores with Rich table."""
    import os
    poker_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "poker_results.txt")
    try:
        with open(poker_file, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        console.print(Panel("[yellow]No high scores yet. Be the first to win![/yellow]", 
                          title="[bold]High Scores[/bold]", border_style="yellow"))
        return
    
    scores_overall = []
    for line in lines:
        line = line.strip()
        if line:
            parts = line.split(",")
            if len(parts) == 2:
                try:
                    int(parts[1])
                    scores_overall.append(parts)
                except ValueError:
                    continue
        
    if not scores_overall:
        console.print(Panel("[yellow]No high scores yet. Be the first to win![/yellow]", 
                          title="[bold]High Scores[/bold]", border_style="yellow"))
        return
        
    # Sort scores (bubble sort - descending order)
    for i in range(len(scores_overall)):
        for j in range(len(scores_overall) - 1):
            try:
                if int(scores_overall[j][1]) < int(scores_overall[j + 1][1]):
                    temp = scores_overall[j]
                    scores_overall[j] = scores_overall[j + 1]
                    scores_overall[j + 1] = temp
            except (ValueError, IndexError):
                continue

    # Display in Rich table
    table = Table(title="🏆 Top 5 High Scores 🏆", show_header=True, header_style="bold magenta", box=box.ROUNDED)
    table.add_column("Rank", style="cyan", justify="center", width=8)
    table.add_column("Player", style="green", width=20)
    table.add_column("Chips", style="yellow", justify="right", width=15)
    
    for i, score in enumerate(scores_overall[:5], 1):
        medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
        table.add_row(medal, score[0], f"[bold green]{score[1]}[/bold green]")
    
    console.print()
    console.print(table)
    console.print()

def play_round(game_deck, user_chips, comp_chips, round_num, player_name):
    """Play a single round with Rich UI."""
    console.clear()
    
    # Round header
    header = Panel(
        Align.center(f"[bold bright_white]🎲 Round {round_num} - Big Blind: 10 chips 🎲[/bold bright_white]"),
        border_style="bright_white",
        box=box.DOUBLE
    )
    console.print(header)
    console.print()
    
    # Deal cards
    user_hand = deck.deal(game_deck)
    comp_hand = deck.deal(game_deck)
    
    if user_hand is None or comp_hand is None:
        console.print("[red]❌ Error: Not enough cards in deck to deal![/red]")
        return [user_chips, comp_chips]
    
    curr_bet = 10
    
    # Check if players have enough chips for blind
    if user_chips < curr_bet:
        console.print(Panel(f"[red]❌ You don't have enough for blind! Need {curr_bet} but only have {user_chips}.[/red]", 
                           border_style="red"))
        return [user_chips, comp_chips]
    
    if comp_chips < curr_bet:
        console.print(Panel(f"[red]❌ PKdude doesn't have enough for blind! Need {curr_bet} but only have {comp_chips}.[/red]", 
                           border_style="red"))
        return [user_chips, comp_chips]
    
    # Deduct blind
    user_chips -= curr_bet
    comp_chips -= curr_bet
    pot = curr_bet * 2
    
    # Get hand ranks
    user_hand_name = deck.get_hand_rank(user_hand)[0]
    user_score = deck.get_hand_rank(user_hand)[1]
    comp_hand_name = deck.get_hand_rank(comp_hand)[0]
    comp_score = deck.get_hand_rank(comp_hand)[1]
    
    # Display initial state
    display_game_state(player_name, user_chips, comp_chips, pot, round_num, user_hand, comp_hand_hidden=True)
    
    # Show user's hand rank
    user_rank_display = display_hand_rank(user_hand, player_name)
    console.print(Panel(f"[bold]{player_name}'s Hand:[/bold] {user_rank_display}", 
                      border_style="cyan", box=box.ROUNDED))
    console.print()
    
    # Betting round - continue until both players have acted
    betting_complete = False
    last_raiser = None  # Track who raised last
    
    while not betting_complete:
        # User's turn
        console.print()
        user_vals = user_bet(user_chips, curr_bet, pot)
        user_choice = user_vals[0]
        user_amount = user_vals[1]
        
        # Check if user wants to quit
        if user_choice == "quit":
            return None  # Return None to signal quit

        if user_choice == "call":
            if curr_bet > 0:
                if curr_bet > user_chips:
                    console.print(f"[red]❌ You don't have enough to call! You need {curr_bet} but only have {user_chips}.[/red]")
                    console.print(Panel("[bold red]You must fold! PKdude wins this round![/bold red]", 
                                      border_style="red", box=box.ROUNDED))
                    comp_chips += pot
                    time.sleep(2)
                    return [user_chips, comp_chips]
                user_chips -= curr_bet
                pot += curr_bet
                console.print(f"[green]✓ {player_name} calls {curr_bet}[/green]")
            else:
                console.print(f"[green]✓ {player_name} checks[/green]")
            time.sleep(1)
            
            # If user called and computer already acted, betting is complete
            if last_raiser == "computer" or curr_bet == 0:
                betting_complete = True
                break

        elif user_choice == "raise":
            # Validate raise amount
            if user_amount > user_chips:
                console.print(f"[red]❌ Invalid raise! Capping to {user_chips} chips.[/red]")
                user_amount = user_chips
            if user_amount > comp_chips:
                console.print(f"[yellow]⚠️  Capping raise to {comp_chips} (computer's available chips).[/yellow]")
                user_amount = comp_chips
            if user_amount < 0:
                console.print("[yellow]⚠️  Raise amount cannot be negative. Setting to 0.[/yellow]")
                user_amount = 0
            
            # Calculate total bet (current bet + raise)
            total_bet = curr_bet + user_amount
            if total_bet > user_chips:
                console.print(f"[red]❌ Total bet ({total_bet}) exceeds your chips ({user_chips})![/red]")
                continue
            
            user_chips -= total_bet
            pot += total_bet
            curr_bet = total_bet
            last_raiser = "user"
            
            if user_amount > 0:
                console.print(f"[green]✓ {player_name} raised by {user_amount} (total bet: {curr_bet})[/green]")
            else:
                console.print(f"[green]✓ {player_name} checked[/green]")
            time.sleep(1)
 
        # Computer decision
        console.print()
        console.print("[dim]PKdude is thinking...[/dim]")
        time.sleep(1.5)
        
        comp_result = computer_analyzer(comp_score, comp_chips, curr_bet, pot, user_chips, can_raise=True)
        comp_choice = comp_result[0]
        comp_amount = comp_result[1]

        if comp_choice == "fold":
            console.print(Panel("[bold green]🎉 PKdude folded. You win this round! 🎉[/bold green]", 
                              border_style="green", box=box.ROUNDED))
            user_chips += pot
            time.sleep(2)
            return [user_chips, comp_chips]

        elif comp_choice == "call":
            if curr_bet > 0:
                if curr_bet > comp_chips:
                    console.print(Panel("[bold green]🎉 PKdude doesn't have enough to call and folds. You win! 🎉[/bold green]", 
                                      border_style="green", box=box.ROUNDED))
                    user_chips += pot
                    time.sleep(2)
                    return [user_chips, comp_chips]
                actual_bet = min(curr_bet, comp_chips)
                console.print(f"[cyan]✓ PKdude calls the bet of {actual_bet}[/cyan]")
                comp_chips -= actual_bet
                pot += actual_bet
            else:
                console.print("[cyan]✓ PKdude checks[/cyan]")
            time.sleep(1)
            
            # If computer called and user already acted, betting is complete
            if last_raiser == "user" or curr_bet == 0:
                betting_complete = True
                break
        
        elif comp_choice == "raise":
            # Computer is raising!
            comp_raise_amount = comp_amount
            total_comp_bet = curr_bet + comp_raise_amount
            
            if total_comp_bet > comp_chips:
                console.print(f"[yellow]⚠️  PKdude's raise exceeds his chips. Capping to available chips.[/yellow]")
                total_comp_bet = comp_chips
                comp_raise_amount = total_comp_bet - curr_bet
            
            if total_comp_bet > user_chips:
                console.print(f"[yellow]⚠️  PKdude's raise exceeds your chips. Capping to your available chips.[/yellow]")
                total_comp_bet = user_chips
                comp_raise_amount = total_comp_bet - curr_bet
            
            comp_chips -= total_comp_bet
            pot += total_comp_bet
            curr_bet = total_comp_bet
            last_raiser = "computer"
            
            console.print(Panel(f"[bold cyan]💰 PKdude raised by {comp_raise_amount}! Total bet is now {curr_bet} 💰[/bold cyan]", 
                              border_style="cyan", box=box.ROUNDED))
            time.sleep(2)
            
            # Update display with new bet
            display_game_state(player_name, user_chips, comp_chips, pot, round_num, user_hand, comp_hand_hidden=True)
            
            # User must now respond to the raise
            # Continue loop to get user's response

    # Showdown
    console.print()
    console.print(Panel("[bold bright_white]🃏 SHOWDOWN 🃏[/bold bright_white]", 
                       border_style="bright_white", box=box.DOUBLE))
    console.print()
    
    # Display both hands revealed
    display_game_state(player_name, user_chips, comp_chips, pot, round_num, user_hand, 
                      comp_hand_hidden=False, comp_hand=comp_hand)
    
    # Show hand ranks
    user_rank = display_hand_rank(user_hand, player_name)
    comp_rank = display_hand_rank(comp_hand, "PKdude")
    
    rank_table = Table.grid(padding=2)
    rank_table.add_column(justify="center")
    rank_table.add_column(justify="center")
    rank_table.add_row(
        Panel(f"[bold]{player_name}:[/bold] {user_rank}", border_style="cyan", box=box.ROUNDED),
        Panel(f"[bold]PKdude:[/bold] {comp_rank}", border_style="magenta", box=box.ROUNDED)
    )
    console.print(rank_table)
    console.print()

    # Determine winner
    round_winner = deck.winner(player_name, user_hand, "PKdude", comp_hand)

    if type(round_winner) == str:
        if round_winner == player_name:
            console.print(Panel(f"[bold green]🎉 {round_winner} wins this round! 🎉[/bold green]\n"
                              f"[yellow]💰 Won {pot} chips![/yellow]", 
                            border_style="green", box=box.ROUNDED))
            user_chips += pot
        else:
            console.print(Panel(f"[bold red]😢 {round_winner} wins this round! 😢[/bold red]\n"
                              f"[yellow]💰 Lost {pot} chips![/yellow]", 
                            border_style="red", box=box.ROUNDED))
            comp_chips += pot
    else:
        console.print(Panel(f"[bold yellow]🤝 It's a tie! Both players have {round_winner[0][1]} 🤝[/bold yellow]\n"
                          f"[yellow]💰 Pot split![/yellow]", 
                        border_style="yellow", box=box.ROUNDED))
        split = pot // 2
        remainder = pot % 2
        user_chips += split
        comp_chips += split + remainder
    
    time.sleep(3)
    return [user_chips, comp_chips]

def main():
    console.clear()
    
    # Welcome screen
    welcome = Panel(
        Align.center(
            "[bold bright_white]🎰 Welcome to Ishaan's 1v1 Poker Game! 🎰[/bold bright_white]\n\n"
            "[cyan]You will be playing PKdude in a best of 5 series![/cyan]\n"
            "[dim]Both players receive 5 random cards (no shared river)[/dim]\n"
            "[dim]PKdude will call or fold based on his hand strength[/dim]"
        ),
        border_style="bright_white",
        box=box.DOUBLE,
        padding=(2, 4)
    )
    console.print(welcome)
    console.print()
    
    player_name = console.input("[bold green]Enter your name: [/bold green]")
    console.print()
    
    game_init = initialize_game()
    load_high_scores()
    
    game_deck = game_init[0]
    user_chips = game_init[1]
    comp_chips = game_init[2]

    game_exited = False
    
    for i in range(5):
        console.print()
        
        # Check if we need a new deck
        if len(game_deck) < 10:
            console.print(Panel("[yellow]🃏 Shuffling new deck... 🃏[/yellow]", border_style="yellow"))
            time.sleep(1)
            game_deck = deck.make_deck()

        result_of_round = play_round(game_deck, user_chips, comp_chips, i+1, player_name)
        
        # Check if user quit
        if result_of_round is None:
            game_exited = True
            break
        
        user_chips = result_of_round[0]
        comp_chips = result_of_round[1]

        # Check if game should end
        if user_chips <= 0:
            console.print()
            console.print(Panel(f"[bold red]😢 {player_name} is out of chips! PKdude wins the game! 😢[/bold red]", 
                              border_style="red", box=box.DOUBLE))
            break
        if comp_chips <= 0:
            console.print()
            console.print(Panel(f"[bold green]🎉 PKdude is out of chips! {player_name} wins the game! 🎉[/bold green]", 
                              border_style="green", box=box.DOUBLE))
            break
        
        # Ask if user wants to continue after each round (except last round)
        if i < 4:  # Don't ask after round 5
            console.print()
            continue_choice = console.input("[dim]Press [bold]Enter[/bold] to continue to next round, or type [bold]'quit'[/bold] to exit: [/dim]").lower().strip()
            if continue_choice in ["quit", "exit", "q"]:
                game_exited = True
                break

    # Game over screen
    console.print()
    
    if game_exited:
        console.print(Panel("[bold yellow]👋 Game Exited by Player 👋[/bold yellow]", 
                          border_style="yellow", box=box.DOUBLE))
    else:
        console.print(Panel("[bold bright_white]🎰 GAME OVER 🎰[/bold bright_white]", 
                          border_style="bright_white", box=box.DOUBLE))
    
    console.print()
    
    final_table = Table(show_header=True, header_style="bold magenta", box=box.ROUNDED)
    final_table.add_column("Player", style="cyan", width=20)
    final_table.add_column("Final Chips", justify="right", style="yellow", width=15)
    final_table.add_row(player_name, f"[bold green]{user_chips}[/bold green]")
    final_table.add_row("PKdude", f"[bold green]{comp_chips}[/bold green]")
    console.print(final_table)
    console.print()
    
    # Save high score (only if game completed, not if exited)
    if not game_exited and user_chips > comp_chips:
        import os
        poker_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "poker_results.txt")
        try:
            with open(poker_file, "a") as file:
                file.write(f"{player_name},{user_chips}\n")
        except IOError:
            console.print("[yellow]⚠️  Warning: Could not save high score to file.[/yellow]")

    # Final message
    if game_exited:
        console.print(Panel(f"[bold yellow]Thanks for playing, {player_name}! Come back soon! 🎰[/bold yellow]", 
                          border_style="yellow", box=box.ROUNDED))
    elif user_chips > comp_chips:
        console.print(Panel(f"[bold green]🎉 Congratulations {player_name}, you won! Great job! 🎉[/bold green]", 
                          border_style="green", box=box.ROUNDED))
    elif comp_chips > user_chips:
        console.print(Panel("[bold red]😢 PKdude wins! Better luck next time! 😢[/bold red]", 
                          border_style="red", box=box.ROUNDED))
    else:
        console.print(Panel("[bold yellow]🤝 It's a tie! Good effort! 🤝[/bold yellow]", 
                          border_style="yellow", box=box.ROUNDED))
    
    console.print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print()
        console.print(Panel("[bold yellow]👋 Game interrupted. Thanks for playing! 👋[/bold yellow]", 
                          border_style="yellow", box=box.ROUNDED))
        console.print()
    except Exception as e:
        console.print()
        console.print(Panel(f"[bold red]❌ An error occurred: {str(e)}[/bold red]", 
                          border_style="red", box=box.ROUNDED))
        console.print()
