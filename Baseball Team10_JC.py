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

# ------------------------ DISPLAY ----------------------------

def display_lineup():
    print("\n" + "-" * 64)
    print(f"{'':3}{'Player':20}{'POS':6}{'AB':6}{'H':6}{'AVG':>6}")
    print("-" * 64)
    for i, p in enumerate(players, start=1):
        avg = p[3] / p[2] if p[2] > 0 else 0
        print(f"{i:<3}{p[0]:20}{p[1]:6}{p[2]:6}{p[3]:6}{avg:6.3f}")
    print("-" * 64)

# ------------------------ ADD PLAYER -------------------------

def add_player():
    name = input("Name: ")
    pos = input("Position: ").upper()

    if pos not in positions:
        print("Invalid position.")
        return

    try:
        ab = int(input("At bats: "))
        hits = int(input("Hits: "))
    except ValueError:
        print("Invalid numbers.")
        return

    players.append([name, pos, ab, hits])
    print("Player added.")

# ------------------------ REMOVE PLAYER ----------------------

def remove_player():
    display_lineup()
    try:
        num = int(input("Number to remove: "))
        if 1 <= num <= len(players):
            removed = players.pop(num - 1)
            print(f"{removed[0]} removed.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")

# ------------------------ MOVE PLAYER ------------------------

def move_player():
    display_lineup()
    try:
        current = int(input("Current lineup number: "))
        new = int(input("New lineup number: "))

        if not (1 <= current <= len(players)) or not (1 <= new <= len(players)):
            print("Invalid positions.")
            return

        player = players.pop(current - 1)
        players.insert(new - 1, player)
        print("Player moved.")
    except ValueError:
        print("Invalid input.")

# --------------------- EDIT POSITION -------------------------

def edit_position():
    display_lineup()
    try:
        num = int(input("Player number: "))
        if not (1 <= num <= len(players)):
            print("Invalid player.")
            return

        pos = input("New position: ").upper()
        if pos not in positions:
            print("Invalid position.")
            return

        players[num - 1][1] = pos
        print("Position updated.")
    except ValueError:
        print("Invalid input.")

# ----------------------- EDIT STATS --------------------------

def edit_stats():
    display_lineup()
    try:
        num = int(input("Player number: "))
        if not (1 <= num <= len(players)):
            print("Invalid player.")
            return

        ab = int(input("At bats: "))
        hits = int(input("Hits: "))

        players[num - 1][2] = ab
        players[num - 1][3] = hits
        print("Stats updated.")
    except ValueError:
        print("Invalid input.")

# --------------------------- MAIN ----------------------------

def main():
    while True:
        show_menu()
        choice = input("Menu option: ")

        if choice == "1":
            display_lineup()
        elif choice == "2":
            add_player()
        elif choice == "3":
            remove_player()
        elif choice == "4":
            move_player()
        elif choice == "5":
            edit_position()
        elif choice == "6":
            edit_stats()
        elif choice == "7":
            print("Bye!")
            break
        else:
            print("Invalid option.")

# -------------------------------------------------------------

if __name__ == "__main__":
    main()
