import numpy as np

players = np.array([
    [1500, 100, 5],
    [800,  200, 3],
    [2300, 300, 8],
    [400,   50, 1],
    [1900, 150, 6]
])

probs = np.array([
    [0.2, 0.7, 0.1],
    [0.6, 0.3, 0.1],
    [0.1, 0.2, 0.7],
    [0.8, 0.1, 0.1],
    [0.3, 0.5, 0.2]
])


# 提取所有玩家的筹码和下注金额
# [ ] 计算筹码总和、平均值、标准差
# [ ] 计算每个特征的平均值（使用 axis）
# [ ] 找出筹码最多的玩家索引
# [ ] 计算每个玩家下注后的剩余筹码
# [ ] 使用 np.where：筹码不足 1000 则 Fold，否则 Call
# [ ] 使用 argmax 获取每个玩家的预测行动索引
# [ ] 打印所有结果并运行验证
bets= players[:,1]
chips= players[:,0]
total_chips=np.sum(chips)
average_chips=np.mean(chips)
std_chips=np.std(chips)
average=np.mean(players,axis=0)
highest_chips=np.argmax(chips)
chips_left=players[:,0]-players[:,1]
Fold_or_Call=np.where(chips<1000,"Fold","Call")
actions=np.argmax(probs,axis=1)
print(bets)
print(chips)
print(total_chips)
print(average_chips)
print(std_chips)
print(average)
print(highest_chips)
print(chips_left)
print(Fold_or_Call)
print(actions)

