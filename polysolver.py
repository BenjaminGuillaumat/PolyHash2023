#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module de résolution du projet Poly#.
"""
from entity import Warehouse
from entity.Product import Product
from services.Map import Map
from services.OrdersScheduler import OrdersScheduler
from services.Codec import Codec


def solve():
    """Résout un challenge donné.
    """
    order_scheduler = OrdersScheduler()
    return OrdersScheduler.return_codec(order_scheduler)
    # print("bonjour")
    # return Map.get_codec()
    # print(map.products)
    # print(map.warehouses)
    # print(map.turn)
    # print(map.max_turn)
    # print(map.orders)
    # print(map.products)
    # a = map.find_warehouse_from_coordinates(0, 0)
    # print(a)

def score_solution(t):
    ...


def save_solution(t, r):
    try:
        with open(t, 'w') as file:
            file.write(r)
        print(f"Les caractères ont été écrits avec succès dans le fichier {t}")
    except Exception as e:
        print(f"Erreur lors de l'écriture dans le fichier {t}: {str(e)}")

