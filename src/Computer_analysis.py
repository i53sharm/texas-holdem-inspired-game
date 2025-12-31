"""
Advanced Computer AI for Poker Game
Uses strategic decision-making based on:
- Hand strength
- Pot odds
- Chip stack management
- Bet size relative to pot
"""

def calculate_pot_odds(pot_size, bet_amount):
    """
    Calculate pot odds as a percentage.
    Returns the percentage of pot you're getting for your bet.
    """
    if bet_amount == 0:
        return 100.0  # Free to check
    
    total_pot_after_call = pot_size + bet_amount
    pot_odds = (pot_size / total_pot_after_call) * 100
    return pot_odds

def calculate_hand_strength_value(hand_score):
    """
    Convert hand score to a strength value (0-100).
    Higher value = stronger hand.
    """
    # Map hand scores to strength values
    strength_map = {
        1: 10,   # High Card
        2: 25,   # One Pair
        3: 40,   # Two Pair
        4: 55,   # Three of a Kind
        5: 65,   # Straight
        6: 75,   # Flush
        7: 85,   # Full House
        8: 92,   # Four of a Kind
        9: 97,   # Straight Flush
        10: 100  # Royal Flush
    }
    return strength_map.get(hand_score, 10)

def calculate_chip_risk_factor(chips, bet_amount):
    """
    Calculate how risky a bet is relative to chip stack.
    Returns value 0-100, where higher = more risky.
    """
    if chips == 0:
        return 100
    
    percentage_of_stack = (bet_amount / chips) * 100
    
    # Risk levels:
    # 0-10% of stack = low risk (0-20)
    # 10-25% of stack = medium risk (20-50)
    # 25-50% of stack = high risk (50-80)
    # 50%+ of stack = very high risk (80-100)
    
    if percentage_of_stack <= 10:
        return percentage_of_stack * 2
    elif percentage_of_stack <= 25:
        return 20 + ((percentage_of_stack - 10) / 15) * 30
    elif percentage_of_stack <= 50:
        return 50 + ((percentage_of_stack - 25) / 25) * 30
    else:
        return 80 + min(20, ((percentage_of_stack - 50) / 50) * 20)

def should_call(hand_score, chips, current_bet, pot_size):
    """
    Strategic decision-making function.
    Returns True if computer should call, False if should fold.
    """
    # If can't afford, must fold
    if current_bet > chips:
        return False
    
    # If bet is 0, always check (free)
    if current_bet == 0:
        return True
    
    # Calculate key metrics
    hand_strength = calculate_hand_strength_value(hand_score)
    pot_odds = calculate_pot_odds(pot_size, current_bet)
    risk_factor = calculate_chip_risk_factor(chips, current_bet)
    
    # Decision logic:
    # 1. Very strong hands (90+) - almost always call unless extremely risky
    if hand_strength >= 90:
        # Only fold if risking >80% of stack with mediocre pot odds
        if risk_factor > 80 and pot_odds < 30:
            return False
        return True
    
    # 2. Strong hands (70-89) - call if pot odds are decent or risk is low
    if hand_strength >= 70:
        # Call if: good pot odds (>40%) OR low risk (<30%)
        if pot_odds > 40 or risk_factor < 30:
            return True
        # Call if medium pot odds (30-40%) and medium risk (30-50%)
        if pot_odds > 30 and risk_factor < 50:
            return True
        # Otherwise, be cautious
        return risk_factor < 40
    
    # 3. Medium hands (40-69) - need good pot odds or low risk
    if hand_strength >= 40:
        # Call if: excellent pot odds (>50%) OR very low risk (<20%)
        if pot_odds > 50 or risk_factor < 20:
            return True
        # Call if good pot odds (40-50%) and low risk (<40%)
        if pot_odds > 40 and risk_factor < 40:
            return True
        # Be more conservative otherwise
        return pot_odds > 45 and risk_factor < 30
    
    # 4. Weak hands (20-39) - need excellent pot odds or very low risk
    if hand_strength >= 20:
        # Only call with excellent pot odds (>60%) OR very low risk (<15%)
        if pot_odds > 60 or risk_factor < 15:
            return True
        # Call if great pot odds (50-60%) and low risk (<25%)
        if pot_odds > 50 and risk_factor < 25:
            return True
        # Very conservative otherwise
        return False
    
    # 5. Very weak hands (0-19) - only call with exceptional pot odds
    # High card - only call if pot odds are excellent (>70%) and risk is minimal (<10%)
    if pot_odds > 70 and risk_factor < 10:
        return True
    # Or if pot odds are incredible (>80%) even with moderate risk
    if pot_odds > 80:
        return True
    
    return False

def calculate_raise_amount(hand_score, chips, pot_size, user_chips):
    """
    Calculate strategic raise amount based on hand strength and situation.
    
    Returns:
        Raise amount (0 if should not raise)
    """
    hand_strength = calculate_hand_strength_value(hand_score)
    
    # Don't raise if we have very few chips (conservative)
    if chips < 20:
        return 0
    
    # Calculate raise based on hand strength and pot size
    # Stronger hands = larger raises
    if hand_strength >= 90:  # Royal Flush, Straight Flush
        # Very aggressive with premium hands
        raise_pct = 0.4  # Raise 40% of pot or up to 30% of chips
        raise_amount = max(int(pot_size * raise_pct), int(chips * 0.3))
    elif hand_strength >= 75:  # Full House, Flush
        # Aggressive with strong hands
        raise_pct = 0.3  # Raise 30% of pot or up to 25% of chips
        raise_amount = max(int(pot_size * raise_pct), int(chips * 0.25))
    elif hand_strength >= 60:  # Straight, Three of a Kind
        # Moderate raise
        raise_pct = 0.2  # Raise 20% of pot or up to 20% of chips
        raise_amount = max(int(pot_size * raise_pct), int(chips * 0.2))
    elif hand_strength >= 45:  # Two Pair
        # Small raise to build pot
        raise_pct = 0.15  # Raise 15% of pot or up to 15% of chips
        raise_amount = max(int(pot_size * raise_pct), int(chips * 0.15))
    else:
        # Weak hands - don't raise
        return 0
    
    # Cap raise to available chips and opponent's chips
    raise_amount = min(raise_amount, chips, user_chips)
    
    # Minimum raise should be at least 10% of pot or 5 chips
    min_raise = max(int(pot_size * 0.1), 5)
    if raise_amount < min_raise:
        return 0
    
    return raise_amount

def should_raise(hand_score, chips, current_bet, pot_size, user_chips):
    """
    Determine if computer should raise instead of just calling.
    
    Returns:
        (should_raise: bool, raise_amount: int)
    """
    # Can't raise if we need to call a bet (must call first, then can raise later)
    # This function is for when computer acts first (current_bet == 0)
    if current_bet > 0:
        return False, 0
    
    # Can't raise if we have no chips
    if chips <= 0:
        return False, 0
    
    hand_strength = calculate_hand_strength_value(hand_score)
    
    # Only raise with medium-strong to very strong hands
    if hand_strength < 45:  # Don't raise with weak hands
        return False, 0
    
    # Calculate raise amount
    raise_amount = calculate_raise_amount(hand_score, chips, pot_size, user_chips)
    
    if raise_amount == 0:
        return False, 0
    
    # Additional conditions for raising:
    # 1. Should have at least 2x the raise amount left after raising
    if chips - raise_amount < raise_amount:
        # Too risky, don't raise
        return False, 0
    
    # 2. Don't raise if it would commit too much of stack
    if raise_amount > chips * 0.5:
        return False, 0
    
    return True, raise_amount

def computer_analyzer(hand_score, chips, current_bet, pot_size=0, user_chips=0, can_raise=True):
    """
    Advanced computer decision-making logic for betting.
    Now supports raising!
    
    Args:
        hand_score: Hand strength (1=High Card, 10=Royal Flush)
        chips: Computer's available chips
        current_bet: Amount computer needs to call (0 if acting first)
        pot_size: Current pot size
        user_chips: User's available chips (for capping raises)
        can_raise: Whether computer can raise (True if acting first or after call)
    
    Returns:
        [action, amount] where action is "raise", "call", or "fold"
        - If "raise": amount is the raise amount
        - If "call": amount is the call amount (current_bet)
        - If "fold": amount is 0
    """
    # If computer can't afford the bet, must fold
    if current_bet > chips:
        return ["fold", 0]
    
    # If bet is 0 (acting first or after user called), consider raising
    if current_bet == 0 and can_raise:
        should_raise_flag, raise_amount = should_raise(hand_score, chips, current_bet, pot_size, user_chips)
        if should_raise_flag:
            return ["raise", raise_amount]
        # Otherwise check (call with 0)
        return ["call", 0]
    
    # If there's a bet to call, decide whether to call, raise, or fold
    if current_bet > 0:
        # First check if we should call
        should_call_bet = should_call(hand_score, chips, current_bet, pot_size)
        
        if not should_call_bet:
            return ["fold", 0]
        
        # If we should call, consider raising instead if we have a strong hand
        if can_raise:
            hand_strength = calculate_hand_strength_value(hand_score)
            
            # With very strong hands, consider raising instead of just calling
            if hand_strength >= 75:  # Full House or better
                raise_amount = calculate_raise_amount(hand_score, chips - current_bet, pot_size + current_bet, user_chips)
                # Only raise if it makes sense (not too risky)
                if raise_amount > 0 and (chips - current_bet - raise_amount) >= raise_amount:
                    # Add the call amount to the raise
                    total_raise = current_bet + raise_amount
                    if total_raise <= chips and total_raise <= user_chips:
                        return ["raise", raise_amount]
            
            # With strong hands, sometimes raise to build pot
            elif hand_strength >= 60 and current_bet < chips * 0.2:  # Straight/Three of a Kind, small bet
                raise_amount = calculate_raise_amount(hand_score, chips - current_bet, pot_size + current_bet, user_chips)
                if raise_amount > 0 and raise_amount <= (chips - current_bet) * 0.3:  # Don't raise too much
                    total_raise = current_bet + raise_amount
                    if total_raise <= chips and total_raise <= user_chips:
                        return ["raise", raise_amount]
        
        # Otherwise just call
        bet_amount = min(current_bet, chips)
        return ["call", bet_amount]
    
    # Default: check
    return ["call", 0]
