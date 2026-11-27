from Environment import *
from Agents import *
from Policy import *
LISTE = []

e = Environment()
i=0
print(e.get_agentsColor())
while not e.is_finish():
    e.step()
    i+=1
    if not i%10:
        n = sum(e.get_agentsColor())
        l= len(e.get_agentsColor())
        print("Tour",i,"rouge:",n,"bleu",l-n)    

print(e.get_agentsColor())
print("nb tour:",i)