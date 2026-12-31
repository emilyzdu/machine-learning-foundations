import numpy as np

player_ids=np.arange(1,10001)
chips=np.full(player_ids.shape,1500)
wins= np.zeros(player_ids.shape,)
chips+=200

print(chips)
print(chips.shape)
print(chips.ndim)
print(chips.size)
print(chips.dtype)