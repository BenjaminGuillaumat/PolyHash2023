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

    with open("./challenges/b_busy_day.in", 'r') as f:



        # line 1 - MAP PARAMETERS/DRONE/TURN -  parse
        height, width, nb_drone, turn, max_drone = [int(v) for v in f.readline().split()] #first line
        Game1.height = height
        Game1.width = width
        Game1.nb_drone = nb_drone
        Game1.turn = turn
        Game1.max_drone = max_drone

        # line 2 - NB PRODUCTS - parse
        nb_products = [int(v) for v in f.readline().split()] #second line
        Game1.nb_products = nb_products

        # line 3 - PRODUCT-TYPE - parse
        products = [int(v) for v in f.readline().split()]
        i = 1
        for j in products:
            Game1.products[i] = j
            i += 1

        # part 4 - NB WAREHOUSE - parse
        nb_warehouse = [int(v) for v in f.readline().split()]
        Game1.nb_warehouse = nb_warehouse

        # part 5 - WAREHOUSE - parse
        for i in range(1, Game1.nb_warehouse[0]+1) :
            warehouse_coord = [int(v) for v in f.readline().split()]
            Game1.warehouse[i] = {}
            Game1.warehouse[i]['coord'] = warehouse_coord
            warehouse_products = [int(v) for v in f.readline().split()]
            n = 1
            for j in warehouse_products:
                Game1.warehouse[i][n] = j
                n += 1

        # part 6 - NB ORDERS - parse
        nb_orders = [int(v) for v in f.readline().split()]
        Game1.nb_orders = nb_orders

        # part 7 - ORDERS - parse
        for i in range(1, Game1.nb_orders[0]+1) :

            orders_coord = [int(v) for v in f.readline().split()]
            Game1.orders[i] = {}
            Game1.orders[i]['coord'] = orders_coord

            nb_order_products = [int(v) for v in f.readline().split()]
            Game1.orders[i]['nb_products'] = nb_order_products

            order_products = [int(v) for v in f.readline().split()]
            Game1.orders[i]['products'] = order_products
            print(order_products)

        print(Game1.warehouse)

