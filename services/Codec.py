from entity.Warehouse import Warehouse


class Codec:
    def __init__(self):
        from services.Map import Map
        self._map = Map()
        self.codec = ""

    def add_instruction(self, action, drone_uuid, product, amount, warehouse_location):
        match action:
            case "L":
                self.encode_load(action, drone_uuid, product, amount, warehouse_location)
            case "D":
                self.encode_delivery()

    def encode_load(self, action, drone_uuid, product, amount, warehouse_location):
        warehouse: Warehouse = self._map.find_warehouse_from_coordinates(warehouse_location[0], warehouse_location[1])
        load_string = f"{drone_uuid} {action} {warehouse.warehouse_uuid} {product.product_type_id} {amount}\n"
        self.codec += load_string

    def encode_delivery(self):
        ...