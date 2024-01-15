#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Module principal pour la mise en oeuvre du projet Poly#.
"""
from services.Map import Map
# Vous pouvez structurer votre code en modules pour améliorer la
# compréhension et faciliter le travail collaboratif
from polyparser import parse_challenge, Game
from polysolver import solve, score_solution, save_solution
from services.Visualisation import Visualisation
from wrapper.GameWrapper import GameWrapper
from services.Codec import Codec
from services.Map import Map

if __name__ == "__main__":
    # On fournit ici un exemple permettant de passer un simple
    # argument (le fichier du challenge) en paramètre. N'hésitez pas à
    # compléter avec d'autres paramètres/options.

    # Consultez la documentation du module argparse:
    # https://docs.python.org/3/library/argparse.html

    import argparse

    parser = argparse.ArgumentParser(description='Solve Poly# challenge.')
    parser.add_argument('challenge', type=str,
                        help='challenge definition filename',
                        metavar="challenge.txt")
    parser.add_argument('output', type=str, default=None,
                        help='output filename',
                        metavar="sortie.txt")
    args = parser.parse_args()

    game: Game = parse_challenge(args.challenge)
    game_wrapper = GameWrapper(game)
    # vis = Visualisation(10).show()
    solution, nb_actions = solve()
    print(solution)
    if args.output is not None:
        # Sauvegarder le fichier généré
        save_solution(args.output,solution,nb_actions)
        print(f"Solution saved in {args.output}")
    print(f"Score: {score_solution(solution)}")