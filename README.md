# Optim_strategies_invest
Optimisation des stratégies d'investissement afin de dégager davantage de bénéfices

L'algorithme doit suggérer une liste des actions les plus rentables que nous devrions acheter pour maximiser le profit d'un client au bout de deux ans.

Les contraintes suivantes seront prises en compte:
- Chaque action ne peut être achetée qu'une seule fois.
- Nous ne pouvons pas acheter une fraction d'action.
- Nous pouvons dépenser au maximum 500 euros par client.

le programme essaie toutes les différentes combinaisons d'actions qui correspondent à nos contraintes, et choisit le meilleur résultat. 
Le programme lit donc un fichier contenant des informations sur les actions, explore toutes les combinaisons possibles et affiche le meilleur investissement.


**_Definitions_**

**Actions**:
– Chaque "Action-#" représente une action dans une entreprise différente. Si vous imaginez la valeur d'une entreprise comme étant une tarte entière, chaque action est comme une part de cette tarte.
**Coût par action** (en euros):
– Le coût d'une action de l'entreprise en euros.
**Bénéfice** (après 2 ans):
– Il s'agit du bénéfice réalisé par le titulaire de l'action après 2 ans d'investissement dans l'entreprise. Le bénéfice est un pourcentage du coût de l'action.
 