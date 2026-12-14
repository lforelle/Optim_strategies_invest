# Optimisation de stratégies d'investissement

Ce projet recherche la combinaison d'actions qui maximise le bénéfice après
deux ans, avec un budget maximal de **500 €**. Une action ne peut être achetée
qu'une seule fois et il n'est pas possible d'acheter une fraction d'action.

Le bénéfice d'une action est calculé ainsi :

```text
bénéfice = coût × pourcentage de bénéfice / 100
```

## Prérequis

- Python 3.8 ou version ultérieure ;
- aucune dépendance externe : la bibliothèque standard de Python suffit.

Un environnement virtuel est donc facultatif. Pour exécuter les scripts depuis
la racine du projet :

```bash
python3 bruteforce.py
python3 optimized.py
```

## Fichiers du projet

```text
Optim_strategies_invest/
├── Liste_d_actions.csv          # Petit jeu de données utilisé par bruteforce.py
├── bruteforce.py                # Recherche exhaustive
├── optimized.py                 # Programmation dynamique
├── dataset1_Python+P7.csv       # Jeu de données volumineux n°1
├── dataset2_Python+P7.csv       # Jeu de données volumineux n°2
```

Les fichiers `solution*_Python+P7.txt` ne sont pas lus par les programmes : ils
servent uniquement de références fournies avec les jeux de données.

## Recherche exhaustive — `bruteforce.py`

Le script lit `Liste_d_actions.csv`, génère toutes les combinaisons possibles,
puis conserve celle dont le coût ne dépasse pas 500 € et dont le bénéfice est le
plus élevé.

Format attendu pour le fichier source :

```csv
Actions #,Coût par action (en euros),Bénéfice (après 2 ans)
Action-1,20,5%
Action-2,30,10%
```

Le script affiche la meilleure combinaison, son coût, son bénéfice et le temps
d'exécution mesuré avec `time.perf_counter()`.

Sur le jeu de données de 20 actions fourni, le résultat est :

```text
Meilleur benefice: 99.08€
Meilleur cout: 498€
```

Cette méthode est utile pour vérifier un petit jeu de données, mais elle est
exponentielle : pour `n` actions, elle examine `2^n` combinaisons. Elle n'est
donc pas adaptée aux fichiers de plusieurs centaines ou milliers d'actions.

## Programmation dynamique — `optimized.py`

Ce script résout le problème du sac à dos 0/1 avec un budget exprimé en
centimes (`500 € = 50 000` centimes). Il conserve dans `dp[budget]` le meilleur
bénéfice trouvé pour chaque budget possible. Le parcours des budgets se fait de
haut en bas : une même action ne peut ainsi pas être ajoutée deux fois.

Le script accepte les CSV au format suivant :

```csv
name,price,profit
Share-XXXX,12.34,25.5
```

Les en-têtes et les lignes non convertibles sont ignorés. Les prix négatifs sont
écartés. Les prix sont convertis en centimes avec `round()` afin d'éviter les
erreurs d'arrondi liées aux nombres à virgule flottante.

Par défaut, le script utilise `dataset2_Python+P7.csv`. Pour choisir un autre
jeu de données, modifiez la constante `CSV_FILE` en début de
[`optimized.py`](optimized.py) :

```python
CSV_FILE = "dataset1_Python+P7.csv"
```

La complexité est `O(n × B)`, où `n` est le nombre d'actions et `B` le budget
en centimes. Ici, `B = 50 000`. Cette approche est bien plus adaptée que la
recherche exhaustive pour les grands jeux de données. Le temps exact affiché
dépend de la machine et ne doit pas être comparé à une valeur fixe.

> Remarque : les fichiers de solution fournis peuvent ne pas correspondre au
> résultat calculé si leurs règles ou leur version de données diffèrent. Le
> programme optimise le bénéfice total sous la contrainte de 500 €.
