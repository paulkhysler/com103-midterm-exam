sports_name = ["Basketball", "Volleyball", "Badminton", "Chess", "Table Tennis"]
sports_cat  = ["Team", "Team", "Individual", "Individual", "Individual"]

# -------------------------------------------------------
#  SECTION AND COORDINATOR INPUT
# -------------------------------------------------------
print()
section = input("Class section: ")
while section == "":
    print("  [Error] Section name cannot be empty. Try again.\n")
    section = input("Class section: ")

coordinator = input("Coordinator name: ")
while coordinator == "":
    print("  [Error] Coordinator name cannot be empty. Try again.\n")
    coordinator = input("Coordinator name: ")

# -------------------------------------------------------
#  SPORTS EVENTS DISPLAY
# -------------------------------------------------------
print()
print("==========================================")
print("   INTRAMURALS -- SPORTS EVENTS")
print("==========================================")

for i in range(5):
    print(str(i + 1) + ". " + sports_name[i].ljust(13) + "[" + sports_cat[i] + "]")

print("==========================================")
print()

# -------------------------------------------------------
#  GAME ENTRY LOOP
# -------------------------------------------------------
games = []

for game_num in range(1, 5):
    print("--- GAME " + str(game_num) + " ---")

    sport_input = input("Sport number (0 to skip): ")
    while not sport_input.isdigit() or int(sport_input) > 5:
        print("  [Error] Invalid input. Enter 0–5 only. Try again.\n")
        sport_input = input("Sport number (0 to skip): ")

    sport_num = int(sport_input)

    if sport_num == 0:
        print()
        continue

    opponent = input("Opposing section: ")
    while opponent == "":
        print("  [Error] Opposing section cannot be empty. Try again.\n")
        opponent = input("Opposing section: ")

    result = input("Result (W/L): ")
    while result != "W" and result != "L":
        print("  [Error] Invalid result. Enter W or L only. Try again.\n")
        result = input("Result (W/L): ")

    if result == "W":
        pts         = 3
        result_label = "WIN"
    else:
        pts         = 0
        result_label = "LOSS"

    games.append([sports_name[sport_num - 1], sports_cat[sport_num - 1], opponent, result_label, pts])
    print()

# -------------------------------------------------------
#  COMPUTE TOTAL POINTS AND STANDING
# -------------------------------------------------------
total = 0
for g in games:
    total += g[4]

if total >= 9:
    standing = "GOLD CONTENDER"
elif total >= 6:
    standing = "SILVER PUSH"
else:
    standing = "KEEP FIGHTING!"

# -------------------------------------------------------
#  GAME RESULTS BOARD
# -------------------------------------------------------
print("=============================================")
print("     " + section + " -- GAME RESULTS BOARD")
print("=============================================")
print("Coordinator : " + coordinator)
print("---------------------------------------------")

for i in range(len(games)):
    sport = games[i][0]
    cat   = games[i][1]
    opp   = games[i][2]
    res   = games[i][3]
    pts   = games[i][4]

    cat_str = "[" + cat + "]"
    print("[" + str(i + 1) + "] " + sport.ljust(12) + cat_str.ljust(14) + "vs " + opp + "  |  Result: " + res.ljust(4) + "  |  Points: " + str(pts))

print("---------------------------------------------")
print("Total Points   : " + str(total))
print("Standing       : " + standing)
print("=============================================")
