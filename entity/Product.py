class Product:
    """
    A class to represent a product.

    Attributes
    ----------
    _product_uuid : int
        A unique identifier for the product.
    _weight : int
        The weight of the product.
    _location : NoneType or Warehouse, Customer, tuple
        The location of the product, initially set to None.
        The location can be a Warehouse or a Customer or a (coordinates tuple)
    """
    def __init__(self, product_uuid: int, weight: int):
        self._product_uuid = product_uuid
        self._weight = weight
        self._location = None

    def __repr__(self):
        return f"{self.__class__.__name__}(product_uuid={self._product_uuid}, weight={self._weight}, location={self._location})"