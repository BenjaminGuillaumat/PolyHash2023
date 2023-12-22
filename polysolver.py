#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module de résolution du projet Poly#.
"""
from services.Map import Map


def solve():
    """Résout un challenge donné.
    """
    map = Map()
    print(map.warehouses)
    print(map.turn)
    print(map.max_turn)
    print(map.orders)
    print(map.products)


def score_solution(t):
    ...


def save_solution(t, r):
    ...
