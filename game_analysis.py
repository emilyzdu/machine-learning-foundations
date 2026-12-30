import csv

items=[]

with open("games.csv","r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["wins"]=int(row["wins"])
        items.append(row)

for player in sorted(items, key = lambda x: x["wins"], reverse=True):
    print(player["name"],player["wins"])
    

def total_wins():
    total=0
    for player in items:
        total+=player["wins"]
    return total

def average_wins():
    total=total_wins()
    average=total/len(items)
    return average

def best_player():
    ranking = sorted(items, key = lambda x: x["wins"], reverse= True)
    return ranking [0]["name"], ranking [0]["wins"]

def high_win_players():
    count = 0
    for player in items:
        if player["wins"]>10:
            count += 1
    return count

print ("Total Wins", total_wins())
print("Average Wins", average_wins())
print("Best Player", best_player())
print("Higher Win Players", high_win_players())

