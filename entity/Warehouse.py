from entity import Order, Product
from entity import Order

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

    def delete_products_from_product_id(self, product_id: int, amount: int) -> list[Product]:
        product_id_objects = self.items.get(product_id)
        if product_id_objects is not None:
            number_of_product_id_objects = len(product_id_objects)
            if number_of_product_id_objects >= amount:
                product_deleted = self.items[product_id][slice(0, amount)]
                self.items[product_id] = self.items[product_id][slice(amount, number_of_product_id_objects)] # on supprime jusqu'a l'index 'amount' puis on garde le reste
                return product_deleted
            else:
                print(f"On ne peux pas supprimer {amount} produit de type {product_id}")
        else:
            print(f"Il n'y a pas l'objet {product_id} dans le warehouse {self.warehouse_uuid}")

    def __repr__(self):
        return f"{self.__class__.__name__}(warehouse_uuid={self.warehouse_uuid}, coordinates={self.coordinates}, items={self.items})"

    def is_product_interesting(self,order:Order): # a revoir
        temp = order.items_to_recover.copy()
        for product_id, amount in temp.items():
            if amount > 0:
                if self.items.get(product_id) is not None:
                    return True
        return False

    def get_product_from_order_at_warehouse(self, order: Order, order_uuid: int):
        available_products = dict()
        for product_id_of_order, amount in order.items_to_recover.items():
            if amount > 0:
                if self.items.get(product_id_of_order) is not None and len(self.items.get(product_id_of_order)) != 0:
                    products = self.items[product_id_of_order][0:amount]
                    available_products[product_id_of_order] = products
                # else:
                #     print(f"Pas le produit {product_id_of_order} dans la warehouse : {self.warehouse_uuid} pour l'order : {order_uuid}")
        return available_products
