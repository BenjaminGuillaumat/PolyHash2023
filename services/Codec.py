from entity.Warehouse import Warehouse
from entity.Order import Order
class Codec:
    def __init__(self):
        from services.Map import Map
        self._map = Map()
        self.codec = ""
        self.nb_action = 0

    def add_instruction(self, action, drone_uuid, product, amount, warehouse_location):
        match action:
            case "L":
                self.encode_load(action, drone_uuid, product, amount, warehouse_location)
                self.nb_action += 1
            case "D":
                self.encode_delivery(action, drone_uuid, product, amount, warehouse_location)
                self.nb_action += 1

    def encode_load(self, action, drone_uuid, product, amount, warehouse_location):
        warehouse: Warehouse = self._map.find_warehouse_from_coordinates(warehouse_location[0], warehouse_location[1])
        load_string = f"{drone_uuid} {action} {warehouse.warehouse_uuid} {product} {amount}\n"
        self.codec += load_string

    def encode_delivery(self, action, drone_uuid, products, amount, customer_location):
        customer: Order = self._map.find_order_from_coordinates(customer_location[0], customer_location[1])
        for product_type, products in products.items():
            print(product_type)
            print(products)
            unload_string = f"{drone_uuid} {action} {customer.order_uuid} {product_type} {len(products)}\n"
            self.codec += unload_string

    def get_codec(self):
        return self.codec

    def get_nb_action(self):
        return self.nb_action