from entity import Order
from entity import Product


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
        A dictionary of Products stored in the warehouse. The keys represent the product identifier and
        the values the product numbers.
    """

    def __init__(self, warehouse_uuid: int, coordinates: tuple, items: dict):
        self.warehouse_uuid = warehouse_uuid
        self.coordinates = coordinates
        self.items = items

    def __repr__(self):
        return (f"{self.__class__.__name__}(warehouse_uuid={self.warehouse_uuid}, coordinates={self.coordinates}, "
                f"items={self.items})")

    def delete_products_from_product_id(self, product_id: int, amount: int) -> list[Product]:
        """
        Deletes products loaded by the drone.

        Parameters
        ----------
        product_id : int
            The id of the product loaded.
        amount : int
            The number of product loaded.
        """
        product_id_objects = self.items.get(product_id)
        if product_id_objects is not None:
            number_of_product_id_objects = len(product_id_objects)
            if number_of_product_id_objects >= amount:
                product_deleted = self.items[product_id][slice(0, amount)]
                # we delete up to the 'amount' index then we keep the rest
                self.items[product_id] = self.items[product_id][slice(amount, number_of_product_id_objects)]
                return product_deleted

    def is_product_interesting(self, order: Order):
        """
        Check if some product of the warehouse are in the order.

        Parameters
        ----------
        order : Order
            The order that the drone is currently solving.
        """
        temp = order.items_to_recover.copy()
        for product_id, amount in temp.items():
            if amount > 0:
                if self.items.get(product_id) is not None:
                    return True
        return False

    def get_product_for_completing_the_order(self, order: Order) -> dict | None:
        """
        Get all the product that the drone need to complete the order.

        Parameters
        ----------
        order : Order
            The order that the drone is currently solving.
        """
        available_products = dict()
        for product_id_of_order, amount in order.items_to_recover.items():
            if amount > 0:
                if self.items.get(product_id_of_order) is not None and len(self.items.get(product_id_of_order)) != 0:
                    products = self.items[product_id_of_order][0:amount]
                    available_products[product_id_of_order] = products
        if len(available_products) == 0:
            return None
        return available_products
