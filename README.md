Projet PolyHash
============

Projet de dévelopement logiciel en programmation python. Sujet Google Hash Code 2016.

Description du projet
========================

Le projet se déroule dans un monde où les livraisons d'achats en ligne ne se font plus par la poste, mais par drone. 
Nous recevons des commandes clients, nous avons des entrepôts remplis de produits, et nous avons des drones qui livrent les produits aux clients. 
L'objectif est de trouver la manière la plus rapide, la plus efficace pour livrer le plus de commandes possible.

# Plan de Développement du Projet

| Tâche                                                   | Responsable       |
|---------------------------------------------------------|-------------------|
| **Structure Globale du Code**                           | L'équipe          |
| **Code de la Structure Globale**                         | Florian           |
| **Parsing du Fichier d'Entrée**                          | Benjamin, Henri   |
| **Réflexion sur la Première Solution Naïve**            | L'équipe          |
| **Code de la Solution Naïve**                            | Florian, Benjamin |
| **Réflexion et Essai de Code de la Méthode Score**       | Henri             |
| **Code de la Structure de l'Algorithme Principal (Non Naïf)** | Benjamin    |
| **Réflexion sur l'Optimisation**                         | L'équipe          |
| **Code des Différentes Optimisations**                   | Florian, Benjamin |
| **Refactoring**                                         | Henri             |
| **Code des Tests Unitaires**                             | Florian           |
| **Code du "Command Line Interface" (CLI)**              | Florian, Benjamin |
| **Création de Vidéos de Fin de Projet**                 | L'équipe          |



## Prodédure d'installation
```python
pip install -r .\requirements.txt
```

## Procédure d'éxécution / Exemple Syntaxe

### CLI et paramètres optionels pour trouver les meilleurs solutions pour chaque challenge

Lorsque vous lancez le programme pour la première fois, il y a une optimisation par défaut. Pour maximiser les scores sur les 4 problèmes proposés, vous pouvez utiliser les indications de la documentation ci-dessous et sélectionner l'optimisation appropriée.

Il existe deux paramètres à renseigner lors de l'exécution du programme :

- Paramètre d'optimisation sur les Orders
- Paramètre d'optimisation sur les Warehouses

Il vous suffit de spécifier les optimisations souhaitées en paramètres en lançant le script.

### Options d'optimisation sur les Orders

- **"SO\<n>"** : Crée des sous-commandes pour livrer une seule commande avec plusieurs drones si celle-ci est trop importante. `<n>` représente la taille à partir de laquelle une commande est considérée comme "conséquente".

- **"ONW"** : Optimisé pour le problème D. Les drones livrent les commandes dans l'ordre croissant des commandes les plus proches de l'entrepôt.

- **"LW"** : Les drones livrent les commandes dans l'ordre croissant des commandes les plus légères en fonction de leurs poids.

- **"LP"** : Les drones livrent les commandes dans l'ordre croissant des commandes comportant le moins de produits au total.

- **"NP"** : Les drones livrent les commandes dans l'ordre croissant des commandes comportant le moins de types de produits différents.

Les optimisations "SO" et "ONW" doivent être utilisées individuellement. Pour "LW", "LP", et "NP", vous pouvez créer des combinaisons en les séparant par des "/". Exemples : "LW/LP" ou "LP/LW/NP".

### Options d'optimisation sur les Warehouses

- **"WAI"** : Privilégie un warehouse qui aura tous les produits nécessaires pour compléter une Order.
- **"W"** : Ne prend pas en compte si un warehouse possède tous les produits de la commande. La commande est remplie en utilisant les premiers warehouses trouvés.

### Options d'optimisation par défaut

Si vous exécutez le script sans préciser aucune optimisation (aucuns arguments), les valeurs par défaut seront :

**Optimisation des orders** : SO16
**Optimisation des warehouses** : W

### Exemples

La syntaxe générale/minimale est
```python
python polyhash.py ./challenges/b_busy_day.in ./res/output.txt
```
**Exemple 1**
```python
python .\polyhash.py ./challenges/b_busy_day.in ./res/output.txt --optimization_order SO10 --optimization_warehouse W
```

**Exemple 2**
```python
python .\polyhash.py ./challenges/b_busy_day.in ./res/output.txt --optimization_order LW/LP --optimization_warehouse WAI
```

**Exemple 3**
```python
python .\polyhash.py ./challenges/b_busy_day.in ./res/output.txt --optimization_order ONW --optimization_warehouse W
```

## Détail stratégie et performance
Notre stratégie a été de diviser le nombre de commandes par le nombre de drones, pour ainsi les répartir. Pour cela, 
nous avons divisé les commandes en "chapter", chaque "chapter" comprenant n (le nombre de drones) commandes. Dans 
chaque chapter chaque drone s'occupe de sa commande (en fonction de son numéro).
Nous résolvons ensuite les "chapters" les uns après les autres jusqu'à finir les commandes.

Pour optimiser cette stratégie, nous trions les commandes. En effet, plus une commande est terminée tôt, plus elle rapporte
de points. Il faut donc privilégier les commandes rapides à livrer au début, avant de continuer sur les plus importantes.
Nous trions donc les commandes selon des critères objectifs, tels que le nombre de produits, le poids total de la commande
ainsi que la présence ou non de tous les produits dans un seul warehouse.

Pour à nouveau gagner des points, nous allons attribuer plus de drones aux commandes les plus grosses, les plus longues 
à réaliser, celles placées en fin de tri. Pour cela, nous créons des sous-commandes, en divisant la commande initiale en
plusieurs parties.
En combinant plusieurs optimisations, nous obtenons nos meilleurs scores.

#### Performances

Peu importe les optimisations et les simulations, notre algorithme est très rapide. Il prend moins de 1 seconde sur toutes
les simulations.
Pour l'espace mémoire utilisé, il va de même, allant de 6 Mo pour la simulation B à 28 Mo pour la plus grosse (la C).

|                          | a_example                 | b_busy_day                | c_redudancy              | d_mother_of_all_warehouses |
|--------------------------|---------------------------|---------------------------|--------------------------|----------------------------|
| Score                    | 236                       | 100105                    | 94753                    | 73233                      |
| Temps d’exécution         | 0.0034210 seconds         | 0.7665758 secondes        | 0.4393482208 secondes    | 0.3413636684 secondes       |
| Utilisation mémoire       | 0.0625 Mo                 | 6.140625 Mo               | 28.2734375 Mo            | 12.0546875 Mo               |


## Description / Structure du projet

### Les entités - entity
Ces entités représentent les objets utiles pour la résolution du challenge.
- Drone
- Order
- Product
- SubOrder
- Warehouse

### Les services - services
La Map est un singleton qui représente la seule instance du jeu en cours pendant la simulation. 
Le Codec permet d'écrire/encoder dans un tampon/buffer chaque instruction réalisée par un drone. 
L'OrderScheduler est le point de départ pour la résolution des challenges. 
La Visualisation permet de visualiser les défis, fonctionnant uniquement pour des petits ensembles de données.
- Map
- Codec
- OrderScheduler
- Visualisation

### Wrapper - wrapper
Le wrapper agit comme intermédiaire entre la Map et le parser, utilisant ce dernier pour compléter les attributs de la Map.
- GameWrapper

### Test
Test test unitaire, on été réalisé et on été très utile après la refactorisation pour vérifier qu'on n'avait rien cassé.
- test_drone
- test_map

Limites du projet
============

Notre ennemi principal durant le projet a été le temps. 

Nous voulions une structure de code claire et efficace dès le début. 
Par conséquent, nous avons eu moins de temps pour réfléchir plus précisément à des optimisations qui nous auraient fait gagner des points de score. 

En revanche, nous avons une structure de projet qui nous correspond et qui nous a permis de travailler facilement et de manipuler tous les objets sans difficultés.

L'équipe
========

Florian Mauberger - florian.mauberger@etu.univ-nantes.fr

Henri Jacquet - henri.jacquet@etu.univ-nantes.fr

Benjamin Guillaumat - benjamin.guillaumat-tailliet@etu.univ-nantes.fr




