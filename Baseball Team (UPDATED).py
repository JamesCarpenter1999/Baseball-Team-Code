# Baseball Team Manager 

positions = ("C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "P")

players = [
    ["Denard Span", "CF", 545, 174],
    ["Brandon Belt", "1B", 533, 127],
    ["Buster Posey", "C", 535, 176],
    ["Hunter Pence", "RF", 485, 174],
    ["Brandon Crawford", "SS", 532, 125],
    ["Eduardo Nunez", "3B", 477, 122],
    ["Joe Panik", "2B", 475, 138],
    ["Jarrett Parker", "LF", 215, 58],
    ["Madison Bumgarner", "P", 103, 21]
]

# --------------------------- MENU ---------------------------

def show_menu():
    print("\nBaseball Team Manager")
    print("MENU OPTIONS")
    print("1 - Display lineup")
    print("2 - Add player")
    print("3 - Remove player")
    print("4 - Move player")
    print("5 - Edit player position")
    print("6 - Edit player stats")
    print("7 - Exit program")
    print("\nPOSITIONS")
    print(", ".join(positions))
    print("=" * 64)

# ---------------------- HELPER FUNCTIONS --------------------

def get_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            num = int(input(prompt))
            if min_val is not None and num < min_val:
                print("Value too low.")
            elif max_val is not None and num > max_val:
                print("Value too high.")
            else:
                return num
        except ValueError:
            print("Enter a valid whole number.")

def get_player_number():
    display_lineup()
    return get_int("Player number: ", 1, len(players)) - 1

def get_position():
    while True:
        pos = input("Position: ").upper()
        if pos in positions:
            return pos
        print("Invalid position.")

# ------------------------ DISPLAY ----------------------------

def display_lineup():
    print("\n" + "-" * 64)
    print(f"{'#':<3}{'Player':20}{'POS':6}{'AB':6}{'H':6}{'AVG':>6}")
    print("-" * 64)

    for i, p in enumerate(players, start=1):
        avg = p[3] / p[2] if p[2] else 0
        print(f"{i:<3}{p[0]:20}{p[1]:6}{p[2]:6}{p[3]:6}{avg:6.3f}")

    print("-" * 64)

# ------------------------ ADD PLAYER -------------------------

def add_player():
    name = input("Name: ").strip()
    pos = get_position()
    ab = get_int("At bats: ", 0)
    hits = get_int("Hits: ", 0, ab)

    players.append([name, pos, ab, hits])
    print(f"{name} added.")

# ------------------------ REMOVE PLAYER ----------------------

def remove_player():
    index = get_player_number()
    removed = players.pop(index)
    print(f"{removed[0]} removed.")

# ------------------------ MOVE PLAYER ------------------------

def move_player():
    print("\nSelect player to move:")
    current = get_player_number()

    new_pos = get_int("New lineup number: ", 1, len(players)) - 1

    player = players.pop(current)
    players.insert(new_pos, player)

    print(f"{player[0]} moved.")

# --------------------- EDIT POSITION -------------------------

def edit_position():
    index = get_player_number()
    print(f"Current position: {players[index][1]}")
    players[index][1] = get_position()
    print("Position updated.")

# ----------------------- EDIT STATS --------------------------

def edit_stats():
    index = get_player_number()

    ab = get_int("At bats: ", 0)
    hits = get_int("Hits: ", 0, ab)

    players[index][2] = ab
    players[index][3] = hits

    print("Stats updated.")

# --------------------------- MAIN ----------------------------

def main():
    actions = {
        "1": display_lineup,
        "2": add_player,
        "3": remove_player,
        "4": move_player,
        "5": edit_position,
        "6": edit_stats
    }

    while True:
        show_menu()
        choice = input("Menu option: ")

        if choice == "7":
            print("Goodbye, coach. ⚾")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid option.")

# -------------------------------------------------------------

if __name__ == "__main__":
    main()
