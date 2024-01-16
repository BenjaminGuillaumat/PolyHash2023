class Warehouse:
    """
     A class to represent a warehouse.

    Attributes
    ----------
    warehouse_uuid : int
        A unique identifier for the warehouse.
    coordinates : tuple
        The x, y coordinates of the warehouse, represented as a tuple.
    items : dict
        A dictionary of Products stored in the warehouse. The keys represent the product identifier and the values the product numbers.
    """
    def __init__(self, warehouse_uuid: int, coordinates: tuple, items: dict):
        self.warehouse_uuid = warehouse_uuid
        self.coordinates = coordinates
        self.items = items

    def move_products_to_another_warehouse(self):
        ...

    def __repr__(self):
        return f"{self.__class__.__name__}(warehouse_uuid={self.warehouse_uuid}, coordinates={self.coordinates}, items={self.items})"