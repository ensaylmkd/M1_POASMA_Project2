# Utilisation du programme

## Lancement

```bash
python3 main.py
```

Sans argument, le programme lance les deux règles du cours (`maxScore`, `mostView`) sur 100 agents, avec 200 graines (0 à 199), 1000 tours maximum, sans têtus et avec les gains de départ.

## Options

Les options sont données dans cet ordre :

```text
python3 main.py regles_etape2 tetus bonus_bleu
```

Chaque option vaut `0` pour la désactiver ou `1` pour l'activer. Les options non renseignées sont désactivées.

| Position | Option | Effet si elle vaut 1 |
|---|---|---|
| 1 | Règles étape 2 | Ajoute `copieur` et `copieurHesitant`. |
| 2 | Têtus | Chaque agent a 5 % de chances d'être têtu : il ne change jamais de couleur. |
| 3 | Bonus bleu | Un accord sur le bleu rapporte un bonus de gain (`REWARDBONUS`) aux deux agents. |

Pour activer une option en laissant les précédentes désactivées, il faut mettre des `0` à leur place.

## Exemples de commandes

### Étape 1 : règles du cours

```bash
python3 main.py
```

### Étape 2 : avec `copieur` et `copieurHesitant`

```bash
python3 main.py 1
```

### Étape 3 : têtus

```bash
python3 main.py 1 1
```

### Étape 3 : gains asymétriques (bonus bleu)

```bash
python3 main.py 1 0 1
```

### Têtus et bonus bleu ensemble

```bash
python3 main.py 1 1 1
```


## Lecture des résultats

Le programme affiche une ligne par règle :

```text
Policy_maxScore | convergées: 196 | tours moy: 42.7 | max: 428 | rouge: 96 | bleu: 100
```

Les valeurs correspondent à :
- le nom de la règle ;
- le nombre de parties qui atteignent l'unanimité avant 1000 tours ;
- la moyenne et le maximum des tours, calculés uniquement sur les parties convergées ;
- le nombre de victoires rouges et bleues parmi les parties convergées.

Avec les têtus, l'unanimité n'est possible que si tous les têtus ont la même couleur. Le nombre de parties convergées est donc faible, et les temps ne sont pas comparables à ceux sans têtus.
