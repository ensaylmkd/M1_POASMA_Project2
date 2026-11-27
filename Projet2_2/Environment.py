from config import R,REWARD,PUNITION,REWARDBONUS
from Agents import BaseAgent

class Environment:
    def __init__(self):
        self.agents : list(BaseAgent)= []
    
    def step(self):
        for a1,a2 in self.makePairList():
            self.computeAgentsReward(a1,a2)

            return
    
    def makePairList(self):
        res = []
        agents = self.agents.copy()

        n = len(agents)//2
        for _ in range(n):
            a1 = R.choice(agents)
            agents.remove(a1)
            a2 = R.choice(agents)
            agents.remove(a2)
            res.append([a1,a2])
        return res
    
    def computeAgentsReward(a1:BaseAgent,a2:BaseAgent):
        c1,c2 = a1.color, a2.color
        r = REWARD
        if c1 != c2 :
            r = PUNITION
            print(PUNITION)
        else:
            if false: # si condition spéciale
                print(REWARDBONUS)
        return r
        #TODO gestion Mémoire reward
            
