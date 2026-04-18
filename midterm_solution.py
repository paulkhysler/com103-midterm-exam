# INTRAMURALS WEEK QUICK TRACKER (No try/except, no def(), no imports)

# 1) Ask for section and coordinator
section = input("Class section: ")
coordinator = input("Coordinator name: ")

print(" ")
print("==========================================")
print("   INTRAMURALS -- SPORTS EVENTS")
print("==========================================")

# 2) Hardcoded sports events (display using a loop)
sports = ["Basketball", "Volleyball", "Badminton", "Chess", "Table Tennis"]
categories = ["Team", "Team", "Individual", "Individual", "Individual"]

i = 0
while i < 5:
    # spacing to match sample alignment
    if sports[i] == "Basketball":
        print(" 1. Basketball    [Team]")
    elif sports[i] == "Volleyball":
        print(" 2. Volleyball    [Team]")
    elif sports[i] == "Badminton":
        print(" 3. Badminton     [Individual]")
    elif sports[i] == "Chess":
        print(" 4. Chess         [Individual]")
    else:
        print(" 5. Table Tennis  [Individual]")
    i += 1

print("==========================================")
print(" ")

# 3) Accept 4 game entries (0 to skip)
logged_sport = []
logged_category = []
logged_opponent = []
logged_result_text = []
logged_points = []

game_no = 1
while game_no <= 4:
    print("--- GAME " + str(game_no) + " ---")
    sport_num = int(input("Sport number (0 to skip): "))

    if sport_num == 0:
        print(" ")
        game_no += 1
        continue

    # 4) If valid (1–5), ask opponent and result
    if sport_num >= 1 and sport_num <= 5:
        opponent = input("Opposing section: ")
        result = input("Result (W/L): ")

        # normalize (without using imports)
        result_up = result.upper()

        # 5) Assign points: Win=3, Loss=0
        if result_up == "W":
            pts = 3
            res_text = "WIN"
        else:
            pts = 0
            res_text = "LOSS"

        # store
        logged_sport.append(sports[sport_num - 1])
        logged_category.append(categories[sport_num - 1])
        logged_opponent.append(opponent)
        logged_result_text.append(res_text)
        logged_points.append(pts)

    print(" ")
    game_no += 1

# 6) Compute total points
total_points = 0
k = 0
while k < len(logged_points):
    total_points += logged_points[k]
    k += 1

# 7) Determine standing
if total_points >= 9:
    standing = "GOLD CONTENDER"
elif total_points >= 6:
    standing = "SILVER PUSH"
else:
    standing = "KEEP FIGHTING!"

# 8) Print formatted game results board
print("=============================================")
print("     " + section + " -- GAME RESULTS BOARD")
print("=============================================")
print("Coordinator : " + coordinator)
print("---------------------------------------------")

idx = 0
display_no = 1
while idx < len(logged_sport):
    sport_name = logged_sport[idx]
    cat_name = logged_category[idx]
    opp = logged_opponent[idx]
    res = logged_result_text[idx]
    pts = logged_points[idx]

    # line 1 (sport + category) with simple spacing similar to sample
    if sport_name == "Basketball":
        print("[" + str(display_no) + "] Basketball  [Team]")
    elif sport_name == "Volleyball":
        print("[" + str(display_no) + "] Volleyball  [Team]")
    elif sport_name == "Badminton":
        print("[" + str(display_no) + "] Badminton   [Individual]")
    elif sport_name == "Chess":
        print("[" + str(display_no) + "] Chess       [Individual]")
    else:
        print("[" + str(display_no) + "] Table Tennis [Individual]")

    # line 2
    print("    vs " + opp + "  |  Result: " + res + "   |  Points: " + str(pts))
    print(" ")

    idx += 1
    display_no += 1

print("---------------------------------------------")
print("Total Points   : " + str(total_points))
print("Standing       : " + standing)
print("=============================================")
