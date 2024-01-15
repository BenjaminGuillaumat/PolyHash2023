from entity.Warehouse import Warehouse
from entity.Order import Order
class Codec:
    def __init__(self):
        from services.Map import Map
        self._map = Map()
        self.challenge_answer = ""
        self.nb_action = 0

    def add_instruction(self, action, drone_uuid, product, amount, location):
        match action:
            case "L":
                self.encode_load(action, drone_uuid, product, amount, location)
                self.nb_action += 1
            case "D":
                self.encode_delivery(action, drone_uuid, product, location)
                self.nb_action += 1

    def encode_load(self, action, drone_uuid, product, amount, warehouse_location):
        warehouse: Warehouse = self._map.find_warehouse_from_coordinates(warehouse_location[0], warehouse_location[1])
        load_string = f"{drone_uuid} {action} {warehouse.warehouse_uuid} {product} {amount}\n"
        self.challenge_answer += load_string

    def encode_delivery(self, action, drone_uuid, products, customer_location):
        customer: Order = self._map.find_order_from_coordinates(customer_location[0], customer_location[1])
        for product_type, products in products.items():
            unload_string = f"{drone_uuid} {action} {customer.order_uuid} {product_type} {len(products)}\n"
            self.challenge_answer += unload_string


    def get_challenge_answer(self):
        return self.challenge_answer

    def get_nb_action(self):
        return self.nb_action