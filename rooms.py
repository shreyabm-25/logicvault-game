import random


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def _next_prime(n: int) -> int:
    candidate = n + 1
    while not _is_prime(candidate):
        candidate += 1
    return candidate


def _fib(n: int) -> int:
    """Recursive Fibonacci helper."""
    if n <= 1:
        return n
    return _fib(n - 1) + _fib(n - 2)


def room1_prime_door(player) -> bool:
    """Room 1: Find the next prime number after a random number."""
    num = random.randint(10, 50)
    answer = _next_prime(num)

    print(f"\nROOM 1: Enter the next prime number after {num}.")
    while True:
        user_input = input(">> ").strip()
        if user_input.lower() == "quit":
            return False
        try:
            if int(user_input) == answer:
                print("Door opened!")
                return True
            else:
                player.add_penalty()
                print("Wrong. 10-second penalty.")
        except ValueError:
            player.add_penalty()
            print("Invalid input. 10-second penalty.")


def room2_fibonacci_lock(player) -> bool:
    """Room 2: Enter the next number in a Fibonacci sequence."""
    length = random.randint(5, 8)
    seq = [_fib(i) for i in range(1, length + 1)]
    answer = _fib(length + 1)
    seq_str = ", ".join(str(x) for x in seq)

    print(f"\nROOM 2: {seq_str}, ?")
    while True:
        user_input = input(">> ").strip()
        if user_input.lower() == "quit":
            return False
        try:
            if int(user_input) == answer:
                print("Door opened!")
                return True
            else:
                player.add_penalty()
                print("Wrong. 10-second penalty.")
        except ValueError:
            player.add_penalty()
            print("Invalid input. 10-second penalty.")


def room3_triangle_gate(player) -> bool:
    """Room 3: Pick the set of sides that forms a right-angled triangle."""
    right_triangles = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]
    non_right = [(2, 3, 4), (5, 5, 5), (4, 6, 8), (3, 5, 7), (7, 8, 9)]

    correct_tuple = random.choice(right_triangles)
    wrong_tuples = random.sample(non_right, 2)
    options = [correct_tuple] + wrong_tuples
    random.shuffle(options)

    labels = ["A", "B", "C"]
    correct_label = labels[options.index(correct_tuple)]

    print("\nROOM 3: Which is a right-angled triangle?")
    print(f"A. {options[0]}   B. {options[1]}   C. {options[2]}")

    while True:
        user_input = input(">> ").strip().upper()
        if user_input.lower() == "quit":
            return False
        if user_input == correct_label:
            print("Door opened!")
            return True
        else:
            player.add_penalty()
            print("Wrong. 10-second penalty.")


def _generate_clue_file(filepath: str):
    """Create a clue file where exactly one word appears three times."""
    word_pool = ["key", "door", "lamp", "vault", "lock", "code", "gate", "ring"]
    chosen = random.sample(word_pool, 3)
    words = [chosen[0]] * 3 + [chosen[1]] * 2 + [chosen[2]] * 1
    random.shuffle(words)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(" ".join(words))


def room4_secret_file(player, filepath: str = "clue.txt") -> bool:
    """Room 4: Find the word that appears exactly three times in clue.txt."""
    _generate_clue_file(filepath)

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read().strip()
    except FileNotFoundError:
        print(f"Error: Clue file '{filepath}' not found.")
        return False

    counts = {}
    for word in content.lower().split():
        counts[word] = counts.get(word, 0) + 1

    answer = next((w for w, c in counts.items() if c == 3), "")

    print(f"\nROOM 4: The file contains: {content}")
    print("Which word appears exactly three times?")

    while True:
        user_input = input(">> ").strip().lower()
        if user_input == "quit":
            return False
        if user_input == answer:
            print("Door opened!")
            return True
        else:
            player.add_penalty()
            print("Wrong. 10-second penalty.")
