# Journal de bord – Projet 2 partie 2 (Sujet B : tee-shirt)


## 1. Code


- `Agents.py` : `BaseAgent` s'occupe de gerer la gestion mémoire et communication avec d'autre agent (couleur 1 = rouge, 0 = bleu, `colorAdv`, `tetu`, politique).
- `Policy.py` : règles de mise à jour.
- `Environment.py` : paires au hasard d'agents => donne  les gains et data aux agents => lance la reflexion des agents. stock les scores (`agentsScores`, indexés par id), arrêt à l'unanimité ou à 1000 tours.
- `config.py` : générateur random,`R` partagé, `R_changeSeed(seed)` et gains.


## 2. Protocole


N = 100, 200 graines (0 à 199), 1000 tours max, `REWARD` = 3, `PUNITION` = -2, `REWARDBONUS` = 3, 5 % de têtus. Les gains ont été réglés à la main : avec `maxScore`, 3 et -2 donnent le meilleur comportement.


## 3. Règles


| Règle | Origine | Principe |
|---|---|---|
| `maxScore` | cours | Couleur à plus forte récompense cumulée |
| `mostView` | cours | Couleur la plus vue chez les adversaires |
| `copieur` | personnelle | Prend la couleur du dernier adversaire |
| `copieurHesitant` | personnelle | Comme `copieur`, avec probabilité 0,5 |


## 4. Étape 1


Mon premier essai (graine 9876543210, N de 10 à 10 000) donnait 13 victoires rouges sur 14. Ces essais n'étaient pas indépendants : une même graine donne les mêmes couleurs initiales aux premiers agents. Sur 200 graines :


| Règle | Convergées | Tours (moy.) | Tours (max) | Rouge / Bleu | Gagnant = majorité initiale |
|---|---|---|---|---|---|
| `maxScore` | 196/200 | 42,7 | 428 | 96 / 100 | 171/196 |
| `mostView` | 200/200 | 23,2 | 107 | 94 / 106 | 169/200 |


Aucune couleur n'est favorisée. Le gagnant est la majorité initiale dans environ 85 % des parties : les règles amplifient les petites fluctuations du tirage initial. `maxScore` bloque dans 4 parties. Mon hypothèse, non mesurée, est que les scores cumulés figent les agents.


## 5. Étape 2


| Règle | Convergées | Tours (moy.) | Tours (max) |
|---|---|---|---|
| `mostView` | 200/200 | 23,2 | 107 |
| `maxScore` | 196/200 | 42,7 | 428 |
| `copieurHesitant` | 198/200 | 256,6 | 829 |
| `copieur` | 0/200 | – | – |


- **Plus rapide et plus sûre** : `mostView`, car elle amplifie la majorité observée.
- **`copieur`** : dans une paire rouge/bleu, les deux agents échangent leurs couleurs, donc le nombre de rouges ne change jamais et l'unanimité est impossible.
- **`copieurHesitant`** : elle converge, mais lentement. Elle n'amplifie pas la majorité. Mon interprétation, non mesurée, est que le nombre de rouges suit une marche aléatoire.



## 6. Étape 3 (seul : deux modifications)


J'ai choisi les têtus et les gains asymétriques. Les têtus demandent peu de code, et l'emplacement du bonus de gain existait déjà dans `handle_AgentsInteract`.


### Têtus


Chaque agent est têtu avec probabilité 0,05, avec sa couleur initiale. Un têtu joue et cumule des scores, mais ne change jamais de couleur.


**Prédiction** : si les têtus ont des couleurs différentes, l'unanimité est impossible. Sinon, presque aucun changement mais copieur pourra fonctionnais 


| Règle | Convergées | Tours (moy.) | Tours (max) | Rouge / Bleu |
|---|---|---|---|---|
| `maxScore` | 20/200 | 33,8 | 92 | 8 / 12 |
| `mostView` | 18/200 | 20,2 | 35 | 6 / 12 |
| `copieur` | 24/200 | 218,7 | 651 | 10 / 14 |
| `copieurHesitant` | 28/200 | 137,4 | 402 | 13 / 15 |


**Écart** : quelques parties convergent quand les têtus ont tous la même couleur. Mon calcul donne environ 15 % de parties dans ce cas, pour 9 à 14 % mesurés.

La prédiction sur `copieur` est confirmée : elle ne convergeait jamais (0/200), et elle converge maintenant dans 24 parties. Mon interprétation, non vérifiée partie par partie, est qu'un têtu ne participe pas à l'échange de couleurs, ce qui casse la conservation du nombre de rouges. Les tours moyens ne portent que sur les parties qui convergent, donc ils ne sont pas comparables à l'étape 2. La répartition rouge/bleu repose sur trop peu de parties (18 à 28) pour conclure à un biais.

### Gains asymétriques


Avec `modifGain`, un accord sur le bleu rapporte un bonus de 3 aux deux agents (6 contre 3 pour un accord sur le rouge). Ce bonus vaut pour tous les agents : ce n'est donc pas le jeu cinéma / concert à deux équilibres, mais un cas extrême avec un seul équilibre dominant.


**Prédiction**  : avec `maxScore`, le bleu gagne presque toujours. Les autres règles ne changent pas, car elles n'utilisent pas les scores.

| Règle | Convergées | Tours (moy.) | Tours (max) | Rouge / Bleu |
|---|---|---|---|---|
| `maxScore` | 181/200 | 46,6 | 463 | 13 / 168 |
| `mostView` | 200/200 | 23,2 | 107 | 94 / 106 |
| `copieur` | 0/200 | – | – | – |
| `copieurHesitant` | 198/200 | 256,6 | 829 | 98 / 100 |

**Écart** : la prédiction est confirmée. Avec `maxScore`, le bleu gagne 168 parties convergées sur 181 (93 %), contre environ 50 % sans bonus. Les trois autres règles donnent exactement les mêmes résultats qu'à l'étape 2.

Le bonus a aussi un effet que je n'avais pas prévu : `maxScore` converge moins souvent (181/200 contre 196/200) et plus lentement (46,6 tours contre 42,7). Mon hypothèse, non mesurée, est que le bonus gonfle les scores bleus des agents déjà coordonnés sur le bleu, tandis que les agents rouges restent bloqués sur leur score rouge. Deux camps figés se forment alors plus souvent.



## 8. Problème rencontré


- `R_changeSeed` créait un `R` local, sans effet sur la graine. Corrigé avec `R.seed(seed)`.
- `run()` utilisait `or i > limite`, donc la boucle ne s'arrêtait pas. Corrigé en `and i < limite`.
- Une division par zéro sur `copieur` (liste vide) a révélé qu'elle ne converge jamais.