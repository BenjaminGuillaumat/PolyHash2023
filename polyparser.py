#!/usr/bin/env python3
# -*- coding: utf-8 -*-


"""Module de parsing des fichiers d'entrée pour la mise en oeuvre du projet Poly#."""


class Game:

    def __init__(self):
        self.width: int = None
        self.height: int = None
        self.nb_drone: int = None
        self.turn: int = None
        self.max_drone: int = None
        self.nb_products: int = None
        self.products = {}
        self.nb_warehouse: int = None
        self.warehouse = {}
        self.nb_orders: int = None
        self.orders = {}


def parse_challenge(filename: str = "..\\challenges\\b_busy_day.in") -> object:
    """Lit un fichier de challenge et extrait les informations nécessaires.
    Vous pouvez choisir la structure de données structurées qui va
    représenter votre challenge: dictionnaire, objet, etc
    """
    game = Game()

    with open(filename, 'r') as f:
        # line 1 - MAP PARAMETERS/DRONE/TURN -  parse
        height, width, nb_drone, turn, max_drone = [int(v) for v in f.readline().split()]  # first line
        game.height = height
        game.width = width
        game.nb_drone = nb_drone
        game.turn = turn
        game.max_drone = max_drone

        # line 2 - NB PRODUCTS - parse
        nb_products = [int(v) for v in f.readline().split()]  # second line
        game.nb_products = nb_products

        # line 3 - PRODUCT-TYPE - parse
        products = [int(v) for v in f.readline().split()]
        product_id_type = 0
        for weight in products:
            game.products[product_id_type] = weight
            product_id_type += 1

        # part 4 - NB WAREHOUSE - parse
        nb_warehouse = [int(v) for v in f.readline().split()]
        game.nb_warehouse = nb_warehouse

        # part 5 - WAREHOUSE - parse
        for i in range(0, game.nb_warehouse[0]):
            warehouse_coord = [int(v) for v in f.readline().split()]
            game.warehouse[i] = {}
            game.warehouse[i]['coord'] = tuple(warehouse_coord)
            warehouse_products = [int(v) for v in f.readline().split()]
            n = 0
            for quantity in warehouse_products:
                game.warehouse[i][n] = (quantity, products[n])
                n += 1

        # part 6 - NB ORDERS - parse
        nb_orders = [int(v) for v in f.readline().split()]
        game.nb_orders = nb_orders[0]

        # part 7 - ORDERS - parse
        for i in range(0, game.nb_orders):
            orders_coord = [int(v) for v in f.readline().split()]
            game.orders[i] = {}
            game.orders[i]['coord'] = tuple(orders_coord)

            nb_order_products = [int(v) for v in f.readline().split()]
            game.orders[i]['nb_products'] = nb_order_products[0]

            order_products = [int(v) for v in f.readline().split()]
            game.orders[i]['products'] = order_products
        return game
