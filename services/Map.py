from entity.Order import Order
from entity.Warehouse import Warehouse


class Map:
    """
    A class to represent a map, the game.

    Attributes
    ----------
    width : int
        The width of the map.
    height : int
        The height of the map.
    turn : int
        A counter to keep track of the number of turn or the progress of time in the game, initially set to 0.
    max_turn : int
        The maximum number of turns allowed in the game.
    warehouses : list
        A list to store warehouse objects located on the map.
    orders : list
        A list to store order objects to be fulfilled during the game.
    product_type_with_weight: dict
        Command
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Map, cls).__new__(cls)
            cls._instance.width = None
            cls._instance.height = None
            cls._instance.turn = 0
            cls._instance.max_turn = None
            cls._instance.nb_drone = None
            cls._instance.max_weight_drone = None
            cls._instance.nb_products = None
            cls._instance.products = set()
            cls._instance.nb_warehouse = None
            cls._instance.warehouses = []
            cls._instance.nb_orders = None
            cls._instance.orders = []
            cls._instance.product_type_with_weight = None
            cls._instance
        return cls._instance

    def increase_turn_by(self, n: int):
        """
        Increases the real game time by n times

        Parameters
        ----------
        n : int
            The number of revolutions added during the simulation, max_turn
        """
        self.turn += n

    def increase_turn_by_one(self):
        # Increases the real game time by 1 times
        self.turn += 1


    def find_warehouse_from_coordinates(self, x, y):
        for warehouse in self.warehouses:
            if warehouse._coordinates == (x, y):
                return warehouse
        return None