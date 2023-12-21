class Warehouse:
    """
     A class to represent a warehouse.

    Attributes
    ----------
    _warehouse_uuid : int
        A unique identifier for the warehouse.
    _coordinates : tuple
        The x, y coordinates of the warehouse, represented as a tuple.
    _items : dict
        A dictionary of Products stored in the warehouse. The keys represent the product identifier and the values the product numbers.
    """
    def __init__(self, warehouse_uuid: int, coordinates: tuple, items: dict):
        self._warehouse_uuid = warehouse_uuid
        self._coordinates = coordinates
        self._items = items

    def __repr__(self):
        return f"{self.__class__.__name__}(warehouse_uuid={self._warehouse_uuid}, coordinates={self._coordinates}, items={self._items})"