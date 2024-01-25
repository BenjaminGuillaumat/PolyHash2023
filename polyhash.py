#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module principal pour la mise en oeuvre du projet Poly#."""
from polyparser import parse_challenge, Game
from polysolver import solve, save_solution
from wrapper.GameWrapper import GameWrapper
import time
import psutil

def mesure_memoire():
    process = psutil.Process()
    memoire_utilisee = process.memory_info().rss / (1024 ** 2)  # Convertir en mégaoctets
    return memoire_utilisee

if __name__ == "__main__":
    import argparse

    premiere_mesure = mesure_memoire()
    start_time = time.time()
    parser = argparse.ArgumentParser(description='Solve Poly# challenge.')
    parser.add_argument('challenge', type=str, help='challenge definition filename', metavar="challenge.txt")
    parser.add_argument('output', type=str, default=None,help='output filename', metavar="sortie.txt")
    parser.add_argument('--optimization_order', type=str, default="SO16", help='optimization sequence', metavar="optimization_order")
    parser.add_argument('--optimization_warehouse', type=str, default="W", help='output filename', metavar="optimization_warehouse")
    args = parser.parse_args()

    game: Game = parse_challenge(args.challenge)
    game_wrapper = GameWrapper(game)
    solution, nb_actions = solve(args.optimization_order, args.optimization_warehouse)
    print(solution)
    if args.output is not None:
        save_solution(args.output, solution, nb_actions)
        print(f"Solution saved in {args.output}")

    end_time = time.time()
    print(f"{end_time - start_time} seconds")
    deuxieme_mesure = mesure_memoire()
    print(f"{deuxieme_mesure - premiere_mesure} Mo")
