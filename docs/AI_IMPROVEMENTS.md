# Computer AI Improvements

## Overview
The computer AI has been completely redesigned from a random-based system to a strategic decision-making system based on poker theory.

## Old System (Random-Based)
- Used random percentages to decide fold/call
- High Card: 60% fold chance
- One Pair: 30% fold chance
- No consideration of pot odds, chip stack, or bet size

## New System (Strategic)

### Key Metrics Calculated

1. **Hand Strength Value (0-100)**
   - Maps hand scores to strength values
   - High Card: 10
   - One Pair: 25
   - Two Pair: 40
   - Three of a Kind: 55
   - Straight: 65
   - Flush: 75
   - Full House: 85
   - Four of a Kind: 92
   - Straight Flush: 97
   - Royal Flush: 100

2. **Pot Odds (%)**
   - Calculates what percentage of the pot you're getting for your bet
   - Formula: (pot_size / (pot_size + bet_amount)) * 100
   - Higher pot odds = better value to call

3. **Chip Risk Factor (0-100)**
   - Measures how risky a bet is relative to chip stack
   - 0-10% of stack = Low risk (0-20)
   - 10-25% of stack = Medium risk (20-50)
   - 25-50% of stack = High risk (50-80)
   - 50%+ of stack = Very high risk (80-100)

### Decision Logic by Hand Strength

#### Very Strong Hands (90-100)
- **Royal Flush, Straight Flush**
- Almost always calls
- Only folds if risking >80% of stack with poor pot odds (<30%)

#### Strong Hands (70-89)
- **Full House, Flush**
- Calls if:
  - Good pot odds (>40%) OR
  - Low risk (<30%)
- Also calls with medium pot odds (30-40%) and medium risk (30-50%)
- Otherwise cautious (folds if risk >40%)

#### Medium Hands (40-69)
- **Two Pair, Three of a Kind, Straight**
- Calls if:
  - Excellent pot odds (>50%) OR
  - Very low risk (<20%)
- Also calls with good pot odds (40-50%) and low risk (<40%)
- More conservative otherwise

#### Weak Hands (20-39)
- **One Pair**
- Only calls with:
  - Excellent pot odds (>60%) OR
  - Very low risk (<15%)
- Also calls with great pot odds (50-60%) and low risk (<25%)
- Very conservative otherwise

#### Very Weak Hands (0-19)
- **High Card**
- Only calls with:
  - Exceptional pot odds (>70%) and minimal risk (<10%) OR
  - Incredible pot odds (>80%) even with moderate risk

## Strategic Principles

1. **Pot Odds**: The AI considers whether the pot odds justify calling with a given hand strength
2. **Chip Management**: The AI is more conservative when risking a large portion of its stack
3. **Hand Strength**: Stronger hands call more often, weaker hands need better pot odds
4. **Risk Assessment**: Balances potential reward (pot size) against risk (bet size relative to stack)

## Example Scenarios

### Scenario 1: Small Bet, Large Pot
- Pot: 100, Bet: 10, Hand: One Pair (25 strength)
- Pot Odds: 91% (excellent!)
- Risk: 10% of stack (low)
- **Decision: CALL** (excellent pot odds justify calling with weak hand)

### Scenario 2: Large Bet, Small Pot
- Pot: 20, Bet: 50, Hand: One Pair (25 strength)
- Pot Odds: 29% (poor)
- Risk: 50% of stack (high)
- **Decision: FOLD** (poor pot odds and high risk)

### Scenario 3: Strong Hand, Medium Bet
- Pot: 60, Bet: 30, Hand: Full House (85 strength)
- Pot Odds: 67% (good)
- Risk: 30% of stack (medium)
- **Decision: CALL** (strong hand with decent pot odds)

## Benefits

1. **More Realistic**: Mimics actual poker decision-making
2. **Predictable Patterns**: Players can learn to read the AI's behavior
3. **Strategic Depth**: Makes the game more interesting and challenging
4. **Balanced**: Not too aggressive or too passive
5. **Context-Aware**: Considers all relevant factors, not just hand strength

## Backward Compatibility

The `computer_analyzer()` function now accepts an optional `pot_size` parameter (defaults to 0) to maintain compatibility with existing test code. However, for optimal decision-making, the pot size should always be passed.

