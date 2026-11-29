from Environment import *
from Agents import *
from Policy import *
from config import R_changeSeed

for policy in (Policy_maxScore, Policy_mostView,Policy_copieur, Policy_copieurHesitant):
    T = []
    for s in range(200):
        R_changeSeed(s)
        e = Environment(nbAgent=100, policy=policy)
        i = 0
        while not e.is_finish() and i < Environment.NBROUNDLIMIT:
            e.step()
            i += 1
        if e.is_finish():
            T.append(i)
    print(policy.__name__, "| convergées:", len(T), "| tours moy:", round(sum(T)/len(T), 1) if T else None, "| max:", max(T) if T else None)