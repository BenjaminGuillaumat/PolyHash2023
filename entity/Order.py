from services.Map import Map


class Order:
    """
    A class to represent an order.

    Attributes
    ----------
    order_uuid : int
        A unique identifier for the order.
    destination_coordinates : tuple
        The x, y coordinates of the order's destination, represented as a tuple.
    _content : list
        A list representing the products of the order.
    _nb_products : list
        A list representing the number of each product for the order.
    """
    def __init__(self, order_uuid: int, destination_coordinates: tuple, content: list, nb_products: list):
        self.order_uuid = order_uuid
        self.destination_coordinates = destination_coordinates
        self._content = content
        self._nb_products = nb_products
        self._map = Map()

    def __repr__(self):
        return f"Order(order_uuid={self.order_uuid}, destination_coordinates={self.destination_coordinates}, content={self._content}, nb_products={self._nb_products})"

    def weight_of_order(self):
        total_weight = 0
        set_products = self._map.product_type_with_weight
        for product_id in self._content:
            # filter(isTheRightProduct(), set_products)
            total_weight += set_products[product_id]
        return total_weight