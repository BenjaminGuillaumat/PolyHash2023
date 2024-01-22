from services import Map

class Order:
    """
    A class to represent an order.

    Attributes
    ----------
    order_uuid : int
        A unique identifier for the order.
    destination_coordinates : tuple
        The x, y coordinates of the order's destination, represented as a tuple.
    content : list
        A list representing the products of the order.
    items_to_recover: dict
        A dict with products not yet loaded, product_id -> nb_of_products
    nb_products : int
        number of product in the order
    """
    def __init__(self, order_uuid: int, destination_coordinates: tuple, content: list, nb_products: int, map: Map):
        self.order_uuid = order_uuid
        self.destination_coordinates = destination_coordinates
        self.content = content
        self.items_to_recover = self.create_dict_item_to_recover()
        self.nb_products = nb_products
        self._map = map

    def __repr__(self):
        return f"Order(order_uuid={self.order_uuid}, destination_coordinates={self.destination_coordinates}, content={self.content}, nb_products={self.nb_products})"

    def weight_of_order(self):
        total_weight = 0
        set_products = self._map.product_type_with_weight
        print(self.content)
        for product_id in self.content:
            total_weight += set_products[product_id]
        return total_weight

    def is_completed(self, items_to_recover: dict) -> bool:
        for value in items_to_recover.values():
            if value > 0:
                return False
        return True

    def create_dict_item_to_recover(self):
        dico = dict()
        for product_id in self.content:
            if dico.get(product_id) is not None:
                dico[product_id] += 1
            else:
                dico[product_id] = 1
        return dico
