from services.Map import Map

"""
A class that creates the game using information retrieved by the Parser.
"""


class GameWrapper:
    def __init__(self, game_parameters_object):
        self._game_parameters_object = game_parameters_object
        self._map = Map(100, 100)  # first and only instanciation of Map

    def fill_warehouses(self):
        # self._map.warehouses.append()
        ...

    def fill_orders(self):
        # self._map.orders.append()
        ...
