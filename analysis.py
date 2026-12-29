import csv

items = [ ]

with open ("players.csv","r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["score"] = int(row["score"])
        items.append(row)

for player in sorted(items, key=lambda x: x["score"]):
    print(player["name"], player["score"])

def player_total_score():
    total = 0
    for player in items:
        total += player["score"]
    return total

def player_average_score():
    total = player_total_score()
    average = total / len(items)
    return average

def best_player():
    best = max(items, key=lambda x: x["score"])
    return best["name"], best["score"]

def high_score_players():
    count = 0
    for player in items:
        if player["score"] > 1000:
            count+=1
    return count

print("Total Score:", player_total_score())
print("Average Score:", player_average_score())
print("Best Player:", best_player())
print("High Score Players:", high_score_players())