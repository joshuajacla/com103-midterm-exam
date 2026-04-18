def mlbb_tracker():
   
    ign = input("In-game name (IGN): ")
    rank = input("Current rank: ")

    
    heroes = ["Layla [Marksman]", "Tigreal [Tank]", "Gusion [Assassin]", "Kagura [Mage]", "Chou [Fighter]"]
    
    print("=" * 42)
    print("      MOBILE LEGENDS -- HERO ROSTER")
    print("=" * 42)
    for i in range(len(heroes)):
        print(i + 1, ".", heroes[i])
    print("=" * 42)
    match_ids = []
    match_heroes = []
    match_kdas = []
    match_results = []
    match_tags = []

    
    for i in range(1, 5):
        print("\n--- MATCH", i, "---")
        choice = int(input("Hero number (0 to skip): "))

        if choice == 0:
            continue
        kills = int(input("Kills: "))
        deaths = int(input("Deaths: "))
        assists = int(input("Assists: "))
        res_input = input("Result (W/L): ").upper()
        denom = deaths
        if deaths == 0:
            denom = 1
        kda = (kills + assists) / denom
        if res_input == "W":
            res_word = "WIN"
        else:
            res_word = "LOSS"
            
        if kda >= 5 and res_input == "W":
            tag = "DOMINATION!"
        elif kda >= 5 and res_input == "L":
            tag = "Carried Hard"
        elif kda < 5 and res_input == "W":
            tag = "Team Effort"
        else:
            tag = "Better Luck Next Game"
        match_ids.append(i)
        match_heroes.append(heroes[choice - 1].split(" [")[0])
        match_kdas.append(kda) 
        match_results.append(res_word)
        match_tags.append(tag)

    
    played = len(match_ids)
    if played == 0:
        return

    wins = match_results.count("WIN")
    losses = played - wins
    win_rate = int((wins / played) * 100)

    
    high_kda = -1.0
    best_idx = 0
    for i in range(played):
        if match_kdas[i] > high_kda:
            high_kda = match_kdas[i]
            best_idx = i

    
    header = ign + " -- MATCH LOG (" + rank + ")"
    print("\n" + "=" * 45)
    print(header)
    print("=" * 45)

    for i in range(played):
        kda_val = format(match_kdas[i], ".2f")
        print("[", match_ids[i], "]", match_heroes[i], "| KDA:", kda_val, "|", match_results[i], "|", match_tags[i])

    print("-" * 45)
    print("Matches Played :", played)
    print("Wins           :", wins, "| Losses :", losses)
    print("Win Rate       :", win_rate, "%")
    
    best_kda_str = format(match_kdas[best_idx], ".2f")
    print("Best Match     : [", match_ids[best_idx], "]", match_heroes[best_idx], "(KDA:", best_kda_str, ")")
    print("=" * 45)

mlbb_tracker()
