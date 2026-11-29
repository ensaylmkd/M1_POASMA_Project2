import random 
# Module Random avec seed commune
seed = 321123
R = random.Random(seed)
def R_changeSeed(seed):
    R.seed(seed)

# Récompense
REWARD = 3
PUNITION = -2
REWARDBONUS = 3

