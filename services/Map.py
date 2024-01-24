import math

from entity import Order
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
            cls._instance.initialize()
        return cls._instance

    def initialize(self):
        self.width = None
        self.height = None
        self.turn = 0
        self.max_turn = None
        self.nb_drone = None
        self.max_weight_drone = None
        self.nb_products = None
        self.products = set()
        self.nb_warehouse = None
        self.warehouses = []
        self.nb_orders = None
        self.orders = []
        self.product_type_with_weight = None
        self.challenge_answer = ""

    def reset(self):
        """Réinitialise l'instance à son état initial."""
        self.initialize()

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
        self.turn += 1

    def turn_number_exceeded(self):
        return self.turn > self.max_turn

    def get_order_from_coordinates(self, coordinates: tuple):
        for order in self.orders:
            if order.destination_coordinates == coordinates:
                return order
        return None

    def get_warehouse_from_coordinate(self, coordinates: tuple) -> Warehouse | None:
        for warehouse in self.warehouses:
            if warehouse.coordinates == coordinates:
                return warehouse
        return None

    def get_product_from_order_at_warehouse(self, warehouse: Warehouse, order: dict, order_uuid: int):
        available_products = dict()
        for product_id_of_order, amount in order.items():
            if warehouse.items.get(product_id_of_order) is not None:
                products = warehouse.items[product_id_of_order][0:amount]
                available_products[product_id_of_order] = products
            else:
                print(
                    f"Pas le produit {product_id_of_order} dans la warehouse : {warehouse.warehouse_uuid}"
                    f" pour l'order : {order_uuid}")
        return available_products

    def get_warehouses_near_coordinates(self, coordinates: tuple) -> list[Warehouse]:
        """
        Return a list of warehouses, sorted in ascending order of the distance to the order.
        """
        warehouses_with_distances = []

        for warehouse in self.warehouses:
            warehouse_x, warehouse_y = warehouse.coordinates
            distance = math.sqrt((warehouse_x - coordinates[0]) ** 2 + (warehouse_y - coordinates[1]) ** 2)
            warehouses_with_distances.append((warehouse, distance))

        warehouses_sorted = sorted(warehouses_with_distances, key=lambda x: x[1])

        return [warehouse for warehouse, distance in warehouses_sorted]

    def get_order_near_coordinates(self, coordinates: tuple) -> list[Order]:
        """
        Returns a list of orders, sorted in ascending order of the order's distance from given coordinates.
        Better score for D with order_by_lightweight()
        """
        order_with_distances = []

        for order in self.orders:
            order_x, order_y = order.destination_coordinates
            distance = math.sqrt((order_x - coordinates[0]) ** 2 + (order_y - coordinates[1]) ** 2)
            order_with_distances.append((order, distance))

        orders_sorted = sorted(order_with_distances, key=lambda x: x[1])

        return [order for order, distance in orders_sorted]

    def get_warehouses_to_visit(self, order: Order) -> list[Warehouse]:
        """
        Return the list of the warehouses that the drone will visit to get the products.
        """
        warehouses_to_visit = []
        warehouses = self.get_warehouses_near_coordinates(order.destination_coordinates)
        temp_order_items_to_recover = order.items_to_recover.copy()
        while not order.is_completed(temp_order_items_to_recover):
            for warehouse in warehouses:
                for product_type_id_of_order, amount in temp_order_items_to_recover.items():
                    if amount > 0:
                        products_objects = warehouse.items.get(product_type_id_of_order)
                        if products_objects is not None:
                            amount_in_the_warehouse_from_product_type = len(products_objects)
                            temp_order_items_to_recover[product_type_id_of_order] -= amount_in_the_warehouse_from_product_type
                            if warehouse not in warehouses_to_visit:
                                warehouses_to_visit.append(warehouse)
        return warehouses_to_visit

    def create_suborders(self, large_order: int) -> list[Order]:
        """
        Divide in two the orders with more than 16 products. And then return the new Order list.
        """
        from entity.SubOrder import SubOrder
        res = []
        for order in self.get_order_by_lightweight():
            if len(order.content) > large_order:
                order_content: Order = order.content.copy()
                middle_index = len(order_content) // 2
                order_content.sort()

                while (middle_index + 1) < len(order_content) and order_content[middle_index] == order_content[middle_index + 1]:
                    middle_index = middle_index - 1

                left = order_content[:middle_index]
                right = order_content[middle_index:]
                suborder_1 = SubOrder(order.order_uuid, order.destination_coordinates, left, len(left), self)
                suborder_2 = SubOrder(order.order_uuid, order.destination_coordinates, right, len(right), self)
                res.append(suborder_1)
                res.append(suborder_2)
            else:
                res.append(order)
        return res

    def get_order_by_lightweight(self) -> list[Order]:
        """
        Returns a list of Order, sorted in ascending order of Order weight

        Better score for C and D challenges
        """
        temp_sum_of_order = []
        for order in self.orders:
            order_lightweight_sum = 0
            for product_id, amount in order.items_to_recover.items():
                order_lightweight_sum += self.product_type_with_weight[product_id] * amount
            temp_sum_of_order.append((order_lightweight_sum, order))
        temp_sum_of_order.sort(key=lambda x: x[0])
        return list(map(lambda x: x[1], temp_sum_of_order))

    def get_order_by_less_products(self):
        """
        Returns a list of Order, sorted in ascending order of the number of products per Order

        This method gives a score very close to get_order_by_lightweight
        """
        temp_sum_nb_product_order = []
        for order in self.orders:
            order_nb_product_sum = len(order.content)
            temp_sum_nb_product_order.append((order_nb_product_sum, order))
        temp_sum_nb_product_order.sort(key=lambda x: x[0])
        return list(map(lambda x: x[1], temp_sum_nb_product_order))

    def get_order_by_nb_product_type(self):
        """
        Return a list of Order, sorted in ascending order f the number of product appearance per Order

        This method gives a lower score on each example.
        """
        temp_sum_product_appearance_order = []
        for order in self.orders:
            order_product_appearance_sum = len(order.items_to_recover)
            temp_sum_product_appearance_order.append((order_product_appearance_sum, order))
            temp_sum_product_appearance_order.sort(key=lambda x: x[0])
        return list(map(lambda x: x[1], temp_sum_product_appearance_order))

    def mean_of_criteria_generic(self, *args):
        """
        Allow to return a list of orders based on the mean of their positions across multiple lists.

        # Challenge B is a bit better when we :
            # Mix of get_order_by_lightweight() and get_order_by_less_products()
        """
        order_positions = {}

        for list_index, order_list in enumerate(args):
            for position, order in enumerate(order_list):
                if order.order_uuid in order_positions:
                    order_positions[order.order_uuid]['positions'].append(position + list_index)
                else:
                    order_positions[order.order_uuid] = {'order': order, 'positions': [position + list_index]}

        for uuid, info in order_positions.items():
            mean_position = sum(info['positions']) / len(info['positions'])
            info['mean_position'] = mean_position

        sorted_orders = sorted(order_positions.values(), key=lambda x: x['mean_position'])

        return list(map(lambda x: x['order'], sorted_orders))

    def get_warehouses_to_visit_where_all_is_in(self, order: Order) -> list[Warehouse]:
        """ Version 2 : Un warehouse possédant tous les éléments nécessaire sera privilégié """
        warehouses_to_visit = []
        warehouses = self.get_warehouses_near_coordinates(order.destination_coordinates)

        for warehouse in warehouses:
            temp_order_items_to_recover = order.items_to_recover.copy()
            resu = 0
            for product_type_id, amount in temp_order_items_to_recover.items():
                products_objects = warehouse.items.get(product_type_id)
                if products_objects:
                    if len(products_objects) > amount:
                        temp_order_items_to_recover[product_type_id] -= amount
            for product_type_id, amount in temp_order_items_to_recover.items():
                if amount > 0:
                    resu += 1
            if resu == 0:
                warehouses_to_visit.append(warehouse)
                return warehouses_to_visit

        return self.get_warehouses_to_visit(order)

    def select_the_right_order_optimisation(self, sequence: str):
        optimisations = []
        for optimisation in sequence.split("/"):
            match optimisation:
                case "ONW":
                    return self.get_order_near_coordinates(self.warehouses[0].coordinates)
                case "LW":
                    optimisations.append(self.get_order_by_lightweight())
                case "LP":
                    optimisations.append(self.get_order_by_less_products())
                case "NP":
                    optimisations.append(self.get_order_by_nb_product_type())
                case _:
                    return self.get_order_by_lightweight()

            match optimisation[:2]:
                case "SO":
                    return self.create_suborders(int(optimisation[2:]))
                case _:
                    return self.create_suborders(int(optimisation[2:]))

        return self.mean_of_criteria_generic(*optimisations)

    def select_the_right_warehouse_optimisation(self, optimisation, order):
        match optimisation:
            case "WAI":
                return self.get_warehouses_to_visit_where_all_is_in(order)
            case "W":
                return self.get_warehouses_to_visit(order)
            case _:
                return self.get_warehouses_to_visit(order)