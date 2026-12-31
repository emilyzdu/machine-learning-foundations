import numpy as np

players = np.array([
    [1500, 100, 5],
    [800,  200, 3],
    [2300, 300, 8],
    [400,   50, 1],
    [1900, 150, 6]
])



chips = players[:,0]
wins= players[:,2]
mask= wins>=5
strong_players=players[mask]
mask = chips<1000
poor_players=players[mask]
new_players= players.copy()
mask=new_players[:,0]<1000
new_players[mask, 0]+=500
print(strong_players)
print(poor_players)
print(new_players)
print(players)
print(chips)