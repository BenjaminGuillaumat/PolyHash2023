import math
from cmath import sqrt

from services.Map import Map
from entity.Product import Product


class Drone:
    """
    A class to represent a drone.

    Attributes
    ----------
    drone_uuid : int
        A unique identifier for the drone.
    current_location : tuple or None
        The current x,y coordinates of the drone, represented as a tuple.
    content : list
        A list representing the contents carried by the drone.
        The drone will carry Products
    _map : Map
        A map representing the game.
        The map is a singleton
    """

    def __init__(self, drone_uuid: int):
        self._map = Map()
        self.drone_uuid = drone_uuid
        self.current_location: tuple = None #Inutile pour l'instant : on ne cherche pas à savoir où est chaque drone
        self.content = dict()
        self.current_weight = 0
        self.max_weight = self._map.max_weight_drone

    def __repr__(self):
        return f"{self.__class__.__name__}(drone_uuid={self.drone_uuid}, current_location={self.current_location}, content={self.content})"

    def load(self, product_type_id: int, amount: int, products: list, warehouse_location: tuple = None):
        """
        Loads the specified number of items of the specified product type from a warehouse into the drone's inventory.
        The drone will move to the warehouse using the shortest path before loading if it's not already there.
        Ensures that the total weight after loading does not exceed the drone's maximum load capacity.

        Parameters
        ----------
        product_type : Product
            The type of product to load.
        amount : int
            The number of items to load.
        warehouse_location : tuple
            The geographical coordinates of the warehouse.
        """
        self._map.increase_turn_by_one()
        if self.content.get(product_type_id) is not None:
            self.content[product_type_id].append(products)
        else:
            self.content[product_type_id] = [products]
        self.current_weight += self._map.product_type_with_weight[product_type_id] * amount

    def deliver(self, product_type: Product, amount: int, customer_location: tuple):
        """
        Delivers the specified number of items of a specified product type to a customer.
        The drone will move to the customer's location using the shortest path before delivering if it's not already there.
        Requires that the drone has the specified items in its inventory.

        Parameters
        ----------
        product_type : Product
            The type of product to deliver.
        amount : int
            The number of items to deliver.
        customer_location : tuple
            The geographical coordinates of the customer's location.
        """
        # reinit le poids au déchargmenet
        self._map.increase_turn_by_one()

    def unload(self, product_type: Product, amount: int, warehouse_location: tuple):
        """
        Unloads the specified number of items of a specified product type from the drone's inventory to a warehouse.
        The drone will move to the warehouse using the shortest path before unloading if it's not already there.
        Requires that the drone has the specified items in its inventory.

            Parameters
            ----------
            product_type : Product
                The type of product to unload.
            amount : int
                The number of items to unload.
            warehouse_location : tuple
                The geographical coordinates of the warehouse.
            """
        for _ in self.content:
            self._map.increase_turn_by_one()
        self.content = dict()
        self.current_weight = 0

    def wait(self, turns: int):
        """
        Makes the drone wait at its current location for a specified number of turns.

        Parameters
        ----------
        turns : int
            The number of turns the drone will wait.
        """
        self._map.increase_turn_by(turns)

    def move_to_destination(self, destination_coordinates: tuple):
        """
        Moves the drone to a specified destination.

        Parameters
        ----------
        destination_coordinates : tuple
            The geographical coordinates of the destination.
        """
        f = math.sqrt((abs(self.current_location[0] - self.current_location[1]))**2 + (abs(destination_coordinates[0] - destination_coordinates[1]))**2)
        turn_increased = math.ceil(f)
        self._map.increase_turn_by(turn_increased)
        #print(f"{turn_increased} increased")
        self.current_location = destination_coordinates
        #print(self._map.turn)

    def isFull(self):
        return len(self.content) >= self.max_weight

    def can_load(self,product_id,amount):
        add_weigh = self._map.product_type_with_weight[product_id]*amount
        if self.current_weight + add_weigh > self.max_weight:
            return False
        return True
