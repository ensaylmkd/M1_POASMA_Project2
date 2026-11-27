from config import R

class PolicyBase:
    def __init__(self,agent):
        self.agent = agent

    def computeNextColor(self):
        return self.agent.color 

class Policy_maxScore:
    def __init__(self,agent):
        self.agent = agent

    def computeNextColor(self):
        score = self.agent.env.agentsScores[self.agent.id]
        if score[1] > score[0]:
            return 1
        elif score[1] < score[0]:
            return 0
        
        return R.randint(0,1)

class Policy_mostView:
    def __init__(self,agent):
        self.agent = agent
        self.colorView = [0,0]

    def computeNextColor(self):
        self.colorView[self.agent.colorAdv] += 1
        score = self.colorView
        if score[1] > score[0]:
            return 1
        elif score[1] < score[0]:
            return 0
        
        return R.randint(0,1)