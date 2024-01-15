from entity.Warehouse import Warehouse


class Map:
    """
    Represents a map in a drone delivery simulation game.

    Attributes:
    ----------
    width : int
        The width of the map.
    height : int
        The height of the map.
    turn : int
        A counter to keep track of the number of turns or the progress of time in the game.
    max_turn : int
        The maximum number of turns allowed in the game.
    nb_drone : int
        The number of drones available (max).
    max_weight_drone : int
        The maximum weight that a drone can carry.
    nb_products : int
        The total number of different products.
    products : set
        A set of unique products available in the game.
    nb_warehouse : int
        The number of warehouses on the map.
    warehouses : list
        A list of Warehouse objects representing warehouses on the map.
    nb_orders : int
        The number of orders to be fulfilled in the game.
    orders : list
        A list of Order objects representing customer orders.
    product_type_with_weight : dict
        A dictionary mapping product_id to their weights.
    codec : Codec
        A codec to encode the game's state and actions.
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
            cls._instance.challenge_answer = ""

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

    def turn_number_exceeded(self):
        exceeded = self.turn > self.max_turn
        if exceeded:
            print("Nombre de turn dépassé")
        return exceeded

    def find_warehouse_from_coordinates(self, x, y):
        for warehouse in self.warehouses:
            if warehouse.coordinates == (x, y):
                return warehouse
        return None

    def find_order_from_coordinates(self, x, y):
        for customer in self.orders:
            if customer.destination_coordinates == (x, y):
                return customer
        return None

    def get_product_from_order_at_warehouse(self, warehouse: Warehouse, order: dict):
        available_products = dict()
        for product_id_of_order , amount in order.items():
            if warehouse.items.get(product_id_of_order) is not None:
                products = warehouse.items[product_id_of_order][0:amount]
                available_products[product_id_of_order] = products
            else:
                print(f"Pas le produit {product_id_of_order} dans la warehouse")
        return available_products
