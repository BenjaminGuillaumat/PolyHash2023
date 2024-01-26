from entity.Order import Order
from services import Map


class SubOrder(Order):
    """
    A class to represent a SubOrder.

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
    map : Map
        A map representing the game.
        The map is a singleton
    """
    def __init__(self, order_uuid: int, destination_coordinates: tuple, content: list, nb_products: int, map: Map):
        super().__init__(order_uuid, destination_coordinates, content, nb_products, map)

    def __repr__(self):
        return f"SubOrder(order_uuid={self.order_uuid}, destination_coordinates={self.destination_coordinates}, content={self.content}, nb_products={self.nb_products})"
