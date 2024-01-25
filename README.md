Projet PolyHash
============

Projet de dévelopement logiciel en programmation python. Sujet Google Hash Code 2016.

Description du projet
========================

Le projet se déroule dans un monde où les livraisons d'achats en ligne ne se font plus par la poste mais par drone.
Nous recevons des commandes clients, nous avons des entrepôts remplis de produits et nous avons des drone qui livrent les produits aux clients.
L'objectif et de trouver la manière le plus rapide, la plus efficace pour livrer le plus de commande possible.

Plan de Développement du Projet
============

#### Structure Globale du Code
- **Responsable :** L'équipe

#### Code de la Structure Globale
- **Responsable :** Florian

#### Parsing du Fichier d'Entrée
- **Responsables :** Benjamin, Henri

#### Réflexion sur la Première Solution Naïve
- **Responsables :** L'équipe

#### Code de la Solution Naïve
- **Responsables :** Florian, Benjamin

#### Réflexion et Essai de Code de la Méthode Score
- **Responsable :** Henri

#### Code de la Structure de l'Algorithme Principal (Non Naïf)
- **Responsable :** Benjamin

#### Réflexion sur l'Optimisation
- **Responsables :** L'équipe

#### Code des Différentes Optimisations
- **Responsables :** Florian, Benjamin

#### Refactoring
- **Responsable :** Henri

#### Code des Tests Unitaires
- **Responsable :** Florian

#### Code du "Command Line Interface" (CLI)
- **Responsables :** Florian, Benjamin

#### Création de Vidéos de Fin de Projet
- **Responsables :** L'équipe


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

## Description / Structure du projet

### Les entités - entity
- Drone
- Order
- Product
- SubOrder
- Warehouse

### Les services - services
- Map
- Codec
- OrderScheduler
- Visualisation

### Wrapper - wrapper
- GameWrapper

### Test
- test_drone
- test_map

L'équipe
========

Florian Mauberger - florian.mauberger@etu.univ-nantes.fr

Henri Jacquet - henri.jacquet@etu.univ-nantes.fr

Benjamin Guillaumat - benjamin.guillaumat-tailliet@etu.univ-nantes.fr




