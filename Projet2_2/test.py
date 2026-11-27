from Environment import *

# Test makePairList
e = Environment()
e.agents = [0,1,2,3,4,5,6,7,8,9,18]
for _ in range(5):
    print(e.makePairList())