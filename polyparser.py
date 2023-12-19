#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module de parsing des fichiers d'entrée pour la mise en oeuvre du projet Poly#.
"""

class Game:

    def __init__(self):
        self.width : int = None
        self.height: int = None
        self.nb_drone: int = None
        self.turn : int = None
        self.max_drone: int = None
        self.nb_products: int = None
        self.products = {}
        self.nb_warehouse: int = None
        self.warehouse = {}
        self.nb_orders: int = None
        self.orders = {}


def parse_challenge(filename: str) -> object:
    """Lit un fichier de challenge et extrait les informations nécessaires.
    Vous pouvez choisir la structure de données structurées qui va
    représenter votre challenge: dictionnaire, objet, etc
    """
    Game1 = Game()

    with open(filename, 'r') as f:



        # Lire la première ligne et la découper
        height, width, nb_drone, turn, max_drone = [int(v) for v in f.readline().split()] #first line
        nb_products = [int(v) for v in f.readline().split()] #second line
        products = [int(v) for v in f.readline().split()]

        nb_warehouse = [int(v) for v in f.readline().split()]
        Game1.nb_warehouse = nb_warehouse

        for i in range(1, Game1.nb_warehouse[0]+1) :
            warehouse_coord = [int(v) for v in f.readline().split()]
            Game1.warehouse[i] = {}
            Game1.warehouse[i]['coord'] = warehouse_coord
            warehouse_products = [int(v) for v in f.readline().split()]
            n = 1
            for j in warehouse_products:
                Game1.warehouse[i][n] = j
                n += 1


        print(Game1.warehouse)
        #warehouse_coord = [int(v) for v in f.readline().split()]
        # ... qsdfjkbqsdkdjfqebirg hqerghergergrg

    # print(data)
    #print(products)
    #print(products)



    # 1 line parse
    Game1.height = height
    Game1.width = width
    Game1.nb_drone = nb_drone
    Game1.turn = turn
    Game1.max_drone = max_drone

    # print(Game1.height)
    # print(Game1.width)
    # print(Game1.nb_drone)
    # print(Game1.turn)
    # print(Game1.max_drone)

    # 2 line parse
    Game1.nb_products = nb_products


    # 3 part parse
    i = 1
    for j in products:
        Game1.products[i] = j
        i+=1

    print(Game1.products)

    # 4 part parse
    Game1.nb_warehouse = nb_warehouse

    # 5 part parse

