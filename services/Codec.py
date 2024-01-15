from entity.Warehouse import Warehouse
from entity.Order import Order
class Codec:
    """
    The Codec class is responsible for encoding actions related to drone logistics.
    It encodes instructions for drone actions, including loading and delivering products,
    and maintains a record of these actions.
    """
    def __init__(self):
        """
       Initialize the Codec instance.

       Attributes:
           _map (Map)
           challenge_answer (str): A string to store encoded drone instructions.
           nb_action (int): A count of the number of actions processed.
       """
        from services.Map import Map
        self._map = Map()
        self.challenge_answer = ""
        self.nb_action = 0

    def add_instruction(self, action, drone_uuid, product, amount, location):
        """
        Add an instruction in the result file.

        Parameters:
            action (str): The action type ('L' for load, 'D' for deliver).
            drone_uuid (int): The unique identifier for the drone.
            product (int or dict): The product id or a dict of Product.
            amount (int): The number of products.
            location (tuple): The coordinates where the load or delivery will occur.
        """
        match action:
            case "L":
                self.encode_load(action, drone_uuid, product, amount, location)
                self.nb_action += 1
            case "D":
                self.encode_delivery(action, drone_uuid, product, location)

    def encode_load(self, action, drone_uuid, product, amount, warehouse_location):
        """
        Encodes a loading instruction.

        Parameters:
            action (str): The action type ('L').
            drone_uuid (int): The drone's unique identifier.
            product (int): The product id.
            amount (int): The amount of the product to load.
            warehouse_location (tuple): The coordinates of the warehouse.
        """
        warehouse: Warehouse = self._map.find_warehouse_from_coordinates(warehouse_location[0], warehouse_location[1])
        load_string = f"{drone_uuid} {action} {warehouse.warehouse_uuid} {product} {amount}\n"
        self.challenge_answer += load_string

    def encode_delivery(self, action, drone_uuid, products, customer_location):
        """
       Encodes a delivery instruction.

       Parameters:
           action (str): The action type ('D').
           drone_uuid (int): The drone's unique identifier.
           products (dict): A dictionary of products to be delivered.
           customer_location (tuple): The coordinates of the customer's location.

       Note:
           This method processes each product type in the products dictionary separately.
           For each product type, it creates a string representing the delivery action.
       """
        customer: Order = self._map.find_order_from_coordinates(customer_location[0], customer_location[1])
        for product_type, products in products.items():
            unload_string = f"{drone_uuid} {action} {customer.order_uuid} {product_type} {len(products)}\n"
            self.challenge_answer += unload_string
            self.nb_action += 1

    def get_challenge_answer(self):
        return self.challenge_answer

    def get_nb_action(self):
        return self.nb_action