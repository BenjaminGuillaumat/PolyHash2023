#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module de résolution du projet Poly#.
"""
import os
from services.OrdersScheduler import OrdersScheduler


def solve(order_optimisation_parameter: str, warehouse_optimisation_parameter: str):
    """Résout un challenge donné.

    Parameters
    ----------
    order
    warehouse
    """
    order_scheduler = OrdersScheduler()
    nb_actions, challenge_answer = order_scheduler.setup_orders(order_optimisation_parameter, warehouse_optimisation_parameter)
    return (challenge_answer, nb_actions)

def score_solution(t):
    ...


def save_solution(path: str, challenge_answer, nb_actions):
    try:
        directory_name = path.split("/")[1]
        file_name = path.split("/")[2]
        if not os.path.exists(directory_name):
            os.mkdir(directory_name)
        with open(f"{directory_name}/{file_name}", 'w') as file:
            file.write(str(nb_actions)+"\n")
            file.write(challenge_answer)
        print(f"Les caractères ont été écrits avec succès dans le fichier {path}")
    except Exception as e:
        print(f"Erreur lors de l'écriture dans le fichier {path}: {str(e)}")