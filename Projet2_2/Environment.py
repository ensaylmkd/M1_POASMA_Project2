from config import R,REWARD,PUNITION,REWARDBONUS
from Agents import BaseAgent
from Policy import *

class Environment:
    NBROUNDLIMIT = 1000
    def __init__(self,agents=[],nbAgent=10, policy = Policy_mostView, tetuIn = False, modifGain=False):
        self.agents : list(BaseAgent)= []
        self.agentsScores = []
        self.policy = policy
        self.tetuInGame = tetuIn
        self.gainModifier = modifGain

        for i in range(nbAgent):
            tetu = False
            if self.tetuInGame:
                tetu = R.random() < 0.05
            self.agents.append(BaseAgent(self,i,policy,tetu))
            self.agentsScores.append([0,0])

    def step(self):
        for a1,a2 in self.makePairList():
            self.handle_AgentsInteract(a1,a2)
        self.AgentsReflexionPhase()
    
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
    
    def handle_AgentsInteract(self,a1:BaseAgent,a2:BaseAgent):
        """calcule et met à jour le score des agents.
        Il donne a chaque agent la couleur de son adversaire"""
        c1,c2 = a1.color, a2.color
        a1.colorAdv = c2
        a2.colorAdv = c1
        r = REWARD
        if c1 != c2 :
            r = PUNITION
        else:
            if self.gainModifier and c1 == 0 : # si condition spéciale
                self.agentsScores[a1.id][c1] += REWARDBONUS
                self.agentsScores[a2.id][c2] += REWARDBONUS
        self.agentsScores[a1.id][c1] += r
        self.agentsScores[a2.id][c2] += r

    def AgentsReflexionPhase(self):
        for a in self.agents:
            a.reflexionPhase()

    def get_agentsColor(self):
        return [a.color for a in self.agents]

    def is_finish(self):
        l = self.get_agentsColor()
        return all(x == l[0] for x in l)

    def run(self):
        i=0
        print("nb agent:",len(self.agents))
        print("politique : ",self.policy)
        while not self.is_finish() and i < self.NBROUNDLIMIT:
            self.step()
            i+=1
            if not i%10:
                n = sum(self.get_agentsColor())
                l= len(self.get_agentsColor())
                # print("Tour",i,"rouge:",n,"bleu",l-n)
        print("nb tour:",i) 
        print("Rouge" if self.get_agentsColor()[0] else "Bleu", "WIN")
        