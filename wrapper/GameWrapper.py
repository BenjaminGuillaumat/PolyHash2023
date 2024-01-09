from entity.Order import Order
from entity.Product import Product
from entity.Warehouse import Warehouse
from polyparser import Game
from services.Map import Map
import uuid

"""
A class that creates the game using information retrieved by the Parser.
"""
class GameWrapper:
    def __init__(self, game_parameters_object: Game):
        self._game_parameters_object = game_parameters_object
        self._map = Map()  # first and only instanciation of Map
        self.fill_objects()

    def fill_objects(self):
        self.fill_params()
        self.fill_warehouses()
        self.fill_orders()
        self._map.product_type_with_weight = self._game_parameters_object.products

    def fill_params(self):
        self._map.width = self._game_parameters_object.width
        self._map.height = self._game_parameters_object.height
        self._map.max_turn = self._game_parameters_object.turn
        self._map.max_weight_drone = self._game_parameters_object.max_drone
        self._map.nb_drone = self._game_parameters_object.nb_drone
        self._map.nb_orders = self._game_parameters_object.nb_orders
        self._map.nb_warehouse = self._game_parameters_object.nb_warehouse
        self._map.nb_products = self._game_parameters_object.nb_products

    def fill_warehouses(self):
        warehouses = self._game_parameters_object.warehouse
        for warehouse_uuid, warehouse in warehouses.items():
            coords = warehouse["coord"]
            del warehouse["coord"]
            products = set()
            for product_type_id, (quantity, weight) in warehouse.items():
                for product_number in range(quantity): # this loop is useful for creating the right number of each type of product
                    product = Product(uuid.uuid4(), product_type_id, weight)
                    self._map.products.add(product)
                    products.add(product)
            warehouse_object = Warehouse(warehouse_uuid, coords, products)
            self._map.warehouses.append(warehouse_object)

    def fill_orders(self):
        orders = self._game_parameters_object.orders
        for uuid, order in orders.items():
            coords = order["coord"]
            del order["coord"]
            nb_products = order["nb_products"]
            products = order["products"]
            order_object = Order(uuid, coords, products, nb_products)
            self._map.orders.append(order_object)