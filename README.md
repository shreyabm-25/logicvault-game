# LogicVault: A Text-Based Challenge System Using Python

A timed, text-based Python escape room game where players solve four randomized logic puzzles to unlock doors and compete for a spot on the Top 5 leaderboard.

## Rooms
1. **Prime Door:** Find the next prime number after a randomly generated number.
2. **Fibonacci Lock:** Predict the next number in a Fibonacci sequence.
3. **Triangle Gate:** Identify the single right-angled triangle among three randomized tuples.
4. **Secret File:** Read `clue.txt` and find the word that appears exactly three times.

## Rules
- Each wrong or invalid answer adds a **10-second penalty**.
- Type `quit` at any point to exit without saving your score.
- Final Escape Time = Actual Time + Penalties.

## How to Run
```bash
python main.py
