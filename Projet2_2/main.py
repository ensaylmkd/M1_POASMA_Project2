from Environment import *
from Agents import *
from Policy import *
LISTE = []

e = Environment()
i=0
while not e.is_finish() or i > 1000:
    e.step()
    i+=1
    if not i%10:
        n = sum(e.get_agentsColor())
        l= len(e.get_agentsColor())
        print("Tour",i,"rouge:",n,"bleu",l-n)    

print(e.get_agentsColor()[0])
print("nb tour:",i)