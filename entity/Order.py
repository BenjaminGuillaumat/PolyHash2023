class Order:
    """
    A class to represent an order.

    Attributes
    ----------
    _order_uuid : int
        A unique identifier for the order.
    _destination_coordinates : tuple
        The x, y coordinates of the order's destination, represented as a tuple.
    _content : dict
        A dictionary representing the products of the order. The keys represent the product identifier and the values the product numbers.
    """
    def __init__(self, order_uuid: int, destination_coordinates: tuple):
        self._order_uuid = order_uuid
        self._destination_coordinates = destination_coordinates
        self._content = dict()