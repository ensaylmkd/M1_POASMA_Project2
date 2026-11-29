import sys
from Environment import Environment
from Policy import *
from config import R_changeSeed

N = 100
SEEDS = 200


def main():
    argv = [int(elt) for elt in sys.argv[1:]]

    if any(elt not in [0, 1] for elt in argv):
        print("Erreur : arg que 0 ou 1.")
        return 1

    options = [bool(arg) for arg in argv]
    options += [False] * max(0, 3 - len(options))

    policies = [Policy_maxScore, Policy_mostView]
    tetu = False
    gain = False

    if options[0]:
        print("option 1: règles de l'étape 2 ajoutées (copieur, copieurHesitant)")
        policies += [Policy_copieur, Policy_copieurHesitant]

    if options[1]:
        print("option 2: têtus activés, 5% des agents")
        tetu = True

    if options[2]:
        print("option 3: bonus de gain sur le bleu")
        gain = True

    for policy in policies:
        T, rouge = [], 0
        for s in range(SEEDS):
            R_changeSeed(s)
            e = Environment(nbAgent=N, policy=policy, tetuIn=tetu, modifGain=gain)
            i = 0
            while not e.is_finish() and i < Environment.NBROUNDLIMIT:
                e.step()
                i += 1
            if e.is_finish():
                T.append(i)
                rouge += e.agents[0].color
        print(policy.__name__,
              "| convergées:", len(T),
              "| tours moy:", round(sum(T) / len(T), 1) if T else None,
              "| max:", max(T) if T else None,
              "| rouge:", rouge, "| bleu:", len(T) - rouge)

    return 0


if __name__ == "__main__":
    sys.exit(main())