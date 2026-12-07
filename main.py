import time
from datetime import datetime
import rooms


LEADERBOARD_FILE = "leaderboard.txt"
CLUE_FILE = "clue.txt"


class Player:
    """Stores player name, accumulated penalties, and final escape time."""

    def __init__(self, name: str):
        self.name = name
        self.penalties = 0
        self.escape_time = 0

    def add_penalty(self, seconds: int = 10):
        self.penalties += seconds


def load_leaderboard(filepath: str = LEADERBOARD_FILE) -> list:
    """Load leaderboard entries as a list of (name, escape_time, date) tuples."""
    entries = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    entries.append((parts[0], int(parts[1]), parts[2]))
    except FileNotFoundError:
        pass
    return sorted(entries, key=lambda x: x[1])


def save_score(player: Player, filepath: str = LEADERBOARD_FILE):
    """Append the player's score and date to the leaderboard file."""
    today_str = datetime.now().strftime("%d-%m-%Y")
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(f"{player.name},{player.escape_time},{today_str}\n")


def show_leaderboard():
    """Display the top 5 fastest players."""
    entries = load_leaderboard()
    print("\n===== TOP 5 LEADERBOARD =====")
    if not entries:
        print("No scores recorded yet.")
        return

    print(f"{'Rank':<6} {'Player':<18} {'Escape Time':<14} {'Date'}")
    print("-" * 50)
    for idx, (name, esc_time, date_str) in enumerate(entries[:5], start=1):
        print(f"{idx:<6} {name:<18} {esc_time:<14} {date_str}")


def start_game():
    """Run all four rooms in order and record the escape time."""
    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    player = Player(name)
    print("\nType 'quit' at any time to exit without saving your score.")
    start_time = time.time()

    room_sequence = [
        rooms.room1_prime_door,
        rooms.room2_fibonacci_lock,
        rooms.room3_triangle_gate,
        lambda p: rooms.room4_secret_file(p, CLUE_FILE),
    ]

    for room_func in room_sequence:
        if not room_func(player):
            print("\nYou quit LogicVault. Score was not saved.")
            return

    elapsed = int(round(time.time() - start_time))
    player.escape_time = elapsed + player.penalties

    print("\nYou escaped!")
    print(f"Time: {elapsed} s   Penalty: {player.penalties} s   Escape time: {player.escape_time} s")
    save_score(player)


def main():
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")

        choice = input(">> ").strip()

        if choice == "1":
            start_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye! Thanks for playing LogicVault.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
