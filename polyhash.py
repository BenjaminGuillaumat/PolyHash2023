#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module principal pour la mise en oeuvre du projet Poly#."""
from polyparser import parse_challenge, Game
from polysolver import solve, score_solution, save_solution
from services.Visualisation import Visualisation
from wrapper.GameWrapper import GameWrapper

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Solve Poly# challenge.')
    parser.add_argument('challenge', type=str, help='challenge definition filename', metavar="challenge.txt")
    parser.add_argument('output', type=str, default=None,help='output filename', metavar="sortie.txt")
    # parser.add_argument('optimization', type=str, default="SO16", help='optimization sequence', metavar="optimization")
    #parser.add_argument('optimization_warehouse', type=str, default="W", help='output filename', metavar="sortie.txt")
    args = parser.parse_args()

    game: Game = parse_challenge(args.challenge)
    game_wrapper = GameWrapper(game)
    #optimization = parse_challenge(args.optimization)
    #optimization_warehouse = parse_challenge(args.optimization_warehouse)
    #vis = Visualisation(300,500).show()
    solution, nb_actions = solve()
    print(solution)
    if args.output is not None:
        save_solution(args.output,solution,nb_actions)
        print(f"Solution saved in {args.output}")
    print(f"Score: {score_solution(solution)}")