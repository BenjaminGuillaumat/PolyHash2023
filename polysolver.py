#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module de résolution du projet Poly#.
"""
from entity import Warehouse
from entity.Product import Product
from services.Map import Map


def solve():
    """Résout un challenge donné.
    """
    map = Map()
    # print(map.warehouses)
    for w in map.warehouses:
        w.items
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
    ...
