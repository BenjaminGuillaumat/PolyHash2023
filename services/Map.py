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
                    f"Pas le produit {product_id_of_order} dans la warehouse : {warehouse.warehouse_uuid} pour l'order : {order_uuid}")
        return available_products

    def get_warehouses_near_coordinates(self, coordinates: tuple) -> list[Warehouse]:
        # List to store warehouses and their distances
        warehouses_with_distances = []

        for warehouse in self.warehouses:
            warehouse_x, warehouse_y = warehouse.coordinates
            distance = math.sqrt((warehouse_x - coordinates[0]) ** 2 + (warehouse_y - coordinates[1]) ** 2)
            warehouses_with_distances.append((warehouse, distance))

        warehouses_sorted = sorted(warehouses_with_distances, key=lambda x: x[1])

        return [warehouse for warehouse, distance in warehouses_sorted]

    def get_warehouses_to_visit(self, order: Order) -> list[Warehouse]:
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

    def get_optimised_route(self):
        # self en utilisant get_warehouses_to_visit on va regarder quels warehouse est a faire en premier en regardant le contenu des warehouses
        # compter, regarder on doit faire combien de load dans chaque warehouse
        # l'endroit ou on fais le plus de load sera à faire au début car on sera proche de la position de l'order
        ...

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
        orders_sorted_by_lightweight = []

        for e in temp_sum_of_order:
            orders_sorted_by_lightweight.append(e[1])
        return orders_sorted_by_lightweight

    def get_order_by_less_products(self):
        """
        Returns a list of Order, sorted in ascending order of the number of products per Order

        This method gives a score very close to get_order_by_lightweight
        """
        sum_array = []
        for order in self.orders:
            sum = len(order.content)
            sum_array.append((sum, order))
        sum_array.sort(key=lambda x: x[0])
        temp_a = []
        for e in sum_array:
            temp_a.append(e[1])
        return temp_a

    def get_order_by_nb_product_type(self):
        sum_array = []
        for order in self.orders:
            sum = len(order.items_to_recover)
            sum_array.append((sum, order))
        sum_array.sort(key=lambda x: x[0])
        temp_a = []
        for e in sum_array:
            temp_a.append(e[1])
        return temp_a

    def mean_of_criteria_2(self, l1, l2):
        """
        Allow to return a list of the average of lists

        # Challenge B is a bit better when we :
            # Mix of get_order_by_lightweight() and get_order_by_less_products()
        """
        temp_res = []
        for i in range(len(l1)):
            for j in range(len(l2)):
                x: Order = l1[i]
                y: Order = l2[j]
                if x.order_uuid == y.order_uuid :
                    score = i + j
                    temp_res.append((score, x))
        temp_res.sort(key=lambda x: x[0])
        temp_a = []
        for e in temp_res:
            temp_a.append(e[1])
        return temp_a

    def mean_of_criteria_3(self, list1, list2, list3):
        temp_res = []

        for i, (order1, order2, order3) in enumerate(zip(list1, list2, list3)):
            sum_ind = i
            temp_res.append((sum_ind, order1))

        temp_res.sort(key=lambda x: x[0])
        temp_a = []
        for e in temp_res:
            temp_a.append(e[1])
        return temp_a


    def get_warehouses_to_visit_v2(self, order: Order) -> list[Warehouse]:
        """ Version 2 : Un warehouse possédant tous les éléments nécessaire sera privilégié """
        warehouses_to_visit = []
        warehouses = self.get_warehouses_near_coordinates(order.destination_coordinates)

        for warehouse in warehouses :
            temp_order_items_to_recover = order.items_to_recover.copy()
            resu = 0
            for product_type_id, amount in temp_order_items_to_recover.items() :
                products_objects = warehouse.items.get(product_type_id)
                if products_objects:
                    if len(products_objects) > amount :
                        temp_order_items_to_recover[product_type_id] -= amount
            for product_type_id, amount in temp_order_items_to_recover.items():
                if amount > 0:
                    resu += 1
            if resu == 0:
                warehouses_to_visit.append(warehouse)
                return warehouses_to_visit

        return self.get_warehouses_to_visit(order)

