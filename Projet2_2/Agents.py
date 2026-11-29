from config import R
class BaseAgent:
    name = ""
    def __init__(self,environment,id,policy,is_tetu = False):
        self.env = environment
        self.id = id
        self.policy = policy(self)
        self.tetu = is_tetu

        self.color = 1 if 0.5 < R.random() else 0
        self.colorAdv = 0
    
    def reflexionPhase(self):
        if not self.tetu:
            self.color = self.policy.computeNextColor()      