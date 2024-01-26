#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Main module for implementing the Poly# project."""
import time

import psutil

from polyparser import parse_challenge, Game
from polysolver import solve, save_solution
from wrapper.GameWrapper import GameWrapper


def memory_measure():
    process = psutil.Process()
    memory_used = process.memory_info().rss / (1024 ** 2)  # Convert to megabytes
    return memory_used


if __name__ == "__main__":
    import argparse

    first_measure = memory_measure()
    parser = argparse.ArgumentParser(description='Solve Poly# challenge.')
    parser.add_argument('challenge', type=str, help='challenge definition filename', metavar="challenge.txt")
    parser.add_argument('output', type=str, default=None, help='output filename', metavar="output.txt")
    parser.add_argument('--optimization_order', type=str, default="SO16", help='optimization sequence',
                        metavar="optimization_order")
    parser.add_argument('--optimization_warehouse', type=str, default="W", help='output filename',
                        metavar="optimization_warehouse")
    args = parser.parse_args()

    start_time = time.time()
    game: Game = parse_challenge(args.challenge)
    game_wrapper = GameWrapper(game)
    solution, nb_actions = solve(args.optimization_order, args.optimization_warehouse)
    end_time = time.time()
    print(solution)
    if args.output is not None:
        save_solution(args.output, solution, nb_actions)
        print(f"Solution saved in {args.output}")
    print(f"{end_time - start_time} seconds")
    second_measure = memory_measure()
    print(f"{second_measure - first_measure} Mo")
