import math
from entity.Order import Order
from entity.Product import Product
from services.Map import Map


class Drone:
    """
    A class to represent a drone.

    Attributes
    ----------
    _map : Map
        A map representing the game.
        The map is a singleton
    drone_uuid : int
        A unique identifier for the drone.
    current_location : tuple or None
        The current x,y coordinates of the drone, represented as a tuple.
    content : dict
        A dict representing the contents carried by the drone.
        The drone will carry Products
    current_weight : int
        The current weight of the drone.
    max_weight : int
        The maximum weight the drone can carry.
    codec : class
        The class of the codec.
    """

    def __init__(self, drone_uuid: int, codec):
        self._map = Map()
        self.drone_uuid = drone_uuid
        self.current_location: tuple = None
        self.content = dict()
        self.current_weight = 0
        self.max_weight = self._map.max_weight_drone
        self.codec = codec

    def __repr__(self):
        return f"{self.__class__.__name__}(drone_uuid={self.drone_uuid}, current_location={self.current_location}, content={self.content})"

    def load(self, product_type_id: int, amount: int, products: list, warehouse_location: tuple = None):
        """
        Loads the specified number of items of the specified product type from a warehouse into the drone's inventory.
        The drone will move to the warehouse using the shortest path before loading if it's not already there.
        Ensures that the total weight after loading does not exceed the drone's maximum load capacity.

        Parameters
        ----------
        product_type_id : Product
            The type of product to load.
        amount : int
            The number of items to load.
        products : list
            The products we load.
        warehouse_location : tuple
            The geographical coordinates of the warehouse.
        """
        self.codec.add_instruction("L", self.drone_uuid, product_type_id, len(products), warehouse_location)
        self._map.increase_turn_by_one()
        if self.content.get(product_type_id) is not None:
            self.content[product_type_id].append(products)
        else:
            self.content[product_type_id] = products
        self.current_weight += self._map.product_type_with_weight[product_type_id] * amount

    def unload(self):
        """
        Unloads the specified number of items of a specified product type from the drone's inventory to a warehouse.
        The drone will move to the warehouse using the shortest path before unloading if it's not already there.
        Requires that the drone has the specified items in its inventory.
        """
        ...

    def deliver(self, order: Order):
        """
        Delivers the specified number of items of a specified product type from the drone's inventory to a warehouse.

        Parameters
        ----------
        order : Order
            The orders than the drone will process.
        """
        if len(self.content) > 0:
            self.codec.add_instruction("D", self.drone_uuid, self.content, None, order.destination_coordinates)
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
        f = math.sqrt((abs(self.current_location[0] - destination_coordinates[0])) ** 2 + (abs(self.current_location[1] - destination_coordinates[1])) ** 2)
        turn_increased = math.ceil(f)
        self._map.increase_turn_by(turn_increased)
        self.current_location = destination_coordinates

    def isFull(self):
        return self.current_weight >= self.max_weight

    def can_load(self, product_id, amount):
        """
        Check if the drone can load a new product.

        Parameters
        ----------
        product_id : Product
            A unique identifier for the product type.
        amount : int
            The number of items to load.
        """
        for i in range(amount, 0, -1):
            add_weigh = self._map.product_type_with_weight[product_id] * i
            if self.current_weight + add_weigh < self.max_weight:
                return True, i
        return False, None
