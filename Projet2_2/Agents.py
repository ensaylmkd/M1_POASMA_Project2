from config import R
class BaseAgent:
    name = ""
    def __init__(self,environment,id,policy):
        self.env = environment
        self.id = id
        self.policy = policy(self)

        self.color = R.randint(0,1)
        self.colorAdv = 0
    
    def reflexionPhase(self):
        self.color = self.policy.computeNextColor()        