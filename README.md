# _Optim_strategies_invest_

Optimisation des stratégies d'investissement afin de dégager davantage de bénéfices
L'algorithme suggére une liste des actions les plus rentables que nous devrions acheter pour maximiser le profit d'un client au bout de deux ans.

# Prérequis

- Python 3
- venv et pip pour créer un environnement virtuel et installer les outils
du projet

Sur Debian ou Ubuntu, installez Python et les outils nécessaires avec :
```
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

# Installation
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

# Section 1
## Trouvez une solution brute-force
_Script:_ "**bruteforce.py**"

Les contraintes suivantes ont été prises en compte:
- Chaque action ne peut être achetée qu'une seule fois.
- Nous ne pouvons pas acheter une fraction d'action.
- Nous pouvons dépenser au maximum 500 euros par client.

Le programme lit donc un fichier contenant des informations sur les actions, explore toutes les combinaisons possibles qui correspondent à ces contraintes, choisit le meilleur résultat et affiche le meilleur investissement.

### Definitions

**Actions**:
– Chaque "Action-#" représente une action dans une entreprise différente. Si vous imaginez la valeur d'une entreprise comme étant une tarte entière, chaque action est comme une part de cette tarte.
**Coût par action** (en euros):
– Le co# Section 1ût d'une action de l'entreprise en euros.
**Bénéfice** (après 2 ans):
– Il s'agit du bénéfice réalisé par le titulaire de l'action après 2 ans d'investissement dans l'entreprise. Le bénéfice est un pourcentage du coût de l'action.
 
# Section 2
## Optimisez l'algorithme
_Script:_ "**optimized.py**"

Explorer toutes les combinaisons d'actions possibles n'étant pas necessaire.
Mise en place d'un algorithme plus rapide qui répond en moins d'une seconde.


# Section 3
## Backtestez et optimisez

Exécution sur des ensembles de données antérieurs avec données manquantes ou incorrectes

# Structure du projet
```
Optim_strategies_invest/
├── bruteforce.py
├── optimized.py
├── README.md
└── requirements.txt
```
