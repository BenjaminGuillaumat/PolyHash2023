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
            cls._instance.codec = ""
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
            if warehouse.coordinates == (x, y):
                return warehouse
        return None

    def find_order_from_coordinates(self, x, y):
        for customer in self.orders:
            if customer.destination_coordinates == (x, y):
                return customer
        return None

    # def get_product_from_order_at_warehouse(self, warehouse: Warehouse, order: Order):
    #     r = dict()
    #     # Order(order_uuid=1, destination_coordinates=(1, 1), content=[2, 0], nb_products=[2])
    #     # Warehouse(warehouse_uuid=2, coordinates=(5, 5), items={Product_product_type_id=2, weight=5, location=None), Product_product_type_id=2, weight=5, location=None),
    #     for product_id_of_order in order.content:
    #         if product_id_of_order in warehouse.items.keys():
    #             products = warehouse.items[product_id_of_order] # can have one or a lot of products
    #             if len(products) > 0:
    #                 if r.get(product_id_of_order) is not None:
    #                     r[product_id_of_order] += products[0]
    #                 else:
    #                     r[product_id_of_order] = [products[0]]
    #                 warehouse.items[product_id_of_order].pop(0)
    #             else:
    #                 print("Plus de stock, il faut chercher ailleur")
    #         else:
    #             print("il va falloir aller chercher autre part mdr")
    #     return r

    def get_product_from_order_at_warehouse(self, warehouse: Warehouse, order: dict): # dict = item_to_recover
        available_products = dict()
        for product_id_of_order , amount in order.items():
            if warehouse.items.get(product_id_of_order) is not None:
                products = warehouse.items[product_id_of_order][0:amount]
                available_products[product_id_of_order] = products
                # print(available_products)
            else:
                #print("Pas le produit dans la warehouse")
                ...
            # if available_products.get(product_id_of_order) is not None:
            #     available_products[product_id_of_order]
        return available_products

    def get_codec(self):
        return self.codec


    # def create_set_of_product_type_id(self):
    #     product_id_already_in = set()
    #     for product in self.products:
    #         product_id_already_in.add(product.product_type_id)
