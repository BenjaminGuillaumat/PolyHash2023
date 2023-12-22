from services.Map import Map
from entity.Product import Product


class Drone:
    """
    A class to represent a drone.

    Attributes
    ----------
    _drone_uuid : int
        A unique identifier for the drone.
    _current_location : tuple or None
        The current x,y coordinates of the drone, represented as a tuple.
    _content : list
        A list representing the contents carried by the drone.
        The drone will carry Products
    _map : Map
        A map representing the game.
        The map is a singleton
    """

    def __init__(self, drone_uuid: int):
        self._drone_uuid = drone_uuid
        self._current_location: tuple = None
        self._content = []
        self._map = Map()

    def __repr__(self):
        return f"{self.__class__.__name__}(drone_uuid={self._drone_uuid}, current_location={self._current_location}, content={self._content})"

    def load(self, product_type: Product, amount: int, warehouse_location: tuple):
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
        self._map.increase_turn_by_one()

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
        ...