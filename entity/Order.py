class Order:
    """
    A class to represent an order.

    Attributes
    ----------
    _order_uuid : int
        A unique identifier for the order.
    _destination_coordinates : tuple
        The x, y coordinates of the order's destination, represented as a tuple.
    _content : list
        A list representing the products of the order.
    _nb_products : list
        A list representing the number of each product for the order.
    """
    def __init__(self, order_uuid: int, destination_coordinates: tuple, content: list, nb_products: list):
        self._order_uuid = order_uuid
        self._destination_coordinates = destination_coordinates
        self._content = content
        self._nb_products = nb_products

    def __repr__(self):
        return f"Order(order_uuid={self._order_uuid}, destination_coordinates={self._destination_coordinates}, content={self._content}, nb_products={self._nb_products})"