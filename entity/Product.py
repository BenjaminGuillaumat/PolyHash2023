class Product:
    """
    A class to represent a product.

    Attributes
    ----------
    _product_uuid : int
        A unique identifier for the product.
    product_type_id: int
        An identifier for product type
    _weight : int
        The weight of the product.
    location : NoneType or Warehouse, Customer, tuple
        The location of the product, initially set to None.
        The location can be a Warehouse or a Customer or a (coordinates tuple)
    """
    def __init__(self, product_uuid: int, _product_type_id: int, weight: int, location: tuple):
        self._product_uuid = product_uuid
        self.product_type_id = _product_type_id
        self._weight = weight #Inutile : utiliser le self._map.product_type_with_weight
        self.location = location # Inutile pour l'instant : on créer un méthode simple sans savoir où est chaque produit

    def __repr__(self):
        return f"{self.__class__.__name__}_product_type_id={self.product_type_id}, weight={self._weight}, location={self.location})"