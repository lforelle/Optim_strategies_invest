# _Optim_strategies_invest_

Optimisation des stratégies d'investissement afin de dégager davantage de bénéfices
L'algorithme suggére une liste des actions les plus rentables que nous devrions acheter pour maximiser le profit d'un client au bout de deux ans.
Les contraintes suivantes ont été prises en compte:
- Chaque action ne peut être achetée qu'une seule fois.
- Nous ne pouvons pas acheter une fraction d'action.
- Nous pouvons dépenser au maximum 500 euros par client.

# Prérequis

- Python 3
- venv et pip pour créer un environnement virtuel et installer les outils
du projet

Sur Debian ou Ubuntu, installez Python et les outils nécessaires avec :
```
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

## Installation
Depuis la racine du dépôt, créez et activez un environnement virtuel.

Linux et macOS :
```
python3 -m venv .venv
source .venv/bin/activate
```
Windows PowerShell :
```
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

# Definitions

**Actions**:
- Chaque "Action-#" représente une action dans une entreprise différente. Si vous imaginez la valeur d'une entreprise comme étant une tarte entière, chaque action est comme une part de cette tarte.

**Coût par action** (en euros):
- Le coût d'une action de l'entreprise en euros.

**Bénéfice** (après 2 ans):
- Il s'agit du bénéfice réalisé par le titulaire de l'action après 2 ans d'investissement dans l'entreprise. Le bénéfice est un pourcentage du coût de l'action.


# Section 1
## Trouvez une solution brute-force
_Script:_ "**bruteforce.py**"

Le programme lit un fichier CSV contenant des informations relatives aux actions, explore toutes les combinaisons possibles qui correspondent à ces contraintes, choisit le meilleur résultat et affiche le meilleur investissement.
- Les données d'entrée sont fournies via une fichier "csv" respectant le formattage suivant:
```
Actions #,Coût par action (en euros),Bénéfice (après 2 ans)
Action-1,20,5%
Action-2,30,10%
Action-3,50,15%
...
```
- les données sont parsées, le caractère '%' est retiré puis chaque ligne est stockée sous forme de tuple
- toutes les combinaisons de tuples possibles sont recherchées et stockées dans 'combinations'
- la somme des couts et des benefices est effectuée sur chaque combinaison
- si le cout total est <= 500€ et que le benefice total est > meilleur gain precedent alors la meilleur combinaison est enregistrée puis affichée une fois toutes les combinaisons testées

Nota: Le temps d'exécution du programme est affiché pour comparatif

<ins>Resultat d'execution</ins>:
```
Meilleur benefice: 99.08€
Meilleur cout: 498€
Meilleure combinaison:
------------------------------------
Action     | Cout  |  +X% | Bénéfice
------------------------------------
Action-4   |   70€ |  20% |   14.0€
Action-5   |   60€ |  17% |   10.2€
Action-6   |   80€ |  25% |   20.0€
Action-8   |   26€ |  11% |   2.86€
Action-10  |   34€ |  27% |   9.18€
Action-11  |   42€ |  17% |   7.14€
Action-13  |   38€ |  23% |   8.74€
Action-18  |   10€ |  14% |    1.4€
Action-19  |   24€ |  21% |   5.04€
Action-20  |  114€ |  18% |  20.52€
------------------------------------

Temps d'exécution : 3.51 secondes
```

# Section 2
## Optimisez l'algorithme
_Script:_ "**optimized.py**"

Explorer toutes les combinaisons d'actions possibles n'est pas necessaire, l'utilisation d'un programme dynamique, beaucoup plus rapide, évite de refaire plusieurs fois les mêmes calculs en mémorisant les résultats déjà obtenus pour les réutiliser ensuite.
On utilise un tableau appelé "dp"
- Chaque position du tableau représente un budget possible.
- La valeur stockée représente le meilleur bénéfice que l'on peut obtenir avec ce budget maximal.
    
A chaque nouvelle action, le programme compare deux possibilités :
1. Ne pas acheter cette action : on conserve le bénéfice précédent.
2. Acheter cette action : on ajoute son bénéfice au meilleur résultat obtenu avec le budget restant.

Il conserve ensuite le meilleur des deux résultats.
C'est ainsi que le tableau est progressivement rempli.

Nota: Le temps d'exécution du programme est affiché pour comparatif

<ins>Resultat d'execution</ins>:
```
Meilleur bénéfice: 99.08
Meilleur cout: 498€
Meilleure combinaison:
------------------------------------
Action     | Cout  |  +X% | Bénéfice
------------------------------------
Action-20  |  114€ |  18% |  20.52€
Action-19  |   24€ |  21% |   5.04€
Action-18  |   10€ |  14% |    1.4€
Action-13  |   38€ |  23% |   8.74€
Action-11  |   42€ |  17% |   7.14€
Action-10  |   34€ |  27% |   9.18€
Action-8   |   26€ |  11% |   2.86€
Action-6   |   80€ |  25% |   20.0€
Action-5   |   60€ |  17% |   10.2€
Action-4   |   70€ |  20% |   14.0€
------------------------------------

Temps d'exécution : 0.001857 secondes
```

# Section 3
## Backtestez et optimisez

Exécution sur des ensembles de données antérieurs avec données manquantes ou incorrectes

```

```

# Structure du projet
```
Optim_strategies_invest/
├── bruteforce.py
├── optimized.py
├── README.md
└── requirements.txt
```