from entity import Order, Product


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

    # def which_product_i_must_load(self, order: Order):
    #     """
    #     PAS OUFFFF
    #     Renvoyer des ids plutot et donc utiliser les poids depuis la map
    #     """
    #     # trier dans l'odre du plus lourd au moins lourd car on commence par les plus proches warehouse donc les allé retour moins couteux
    #     # on veut les produits qui peuvent être charger pour commencer la résolution de cette commande
    #     products = []
    #     temp_order_items_to_recover = order.items_to_recover.copy()
    #     for product_id, amount_required in temp_order_items_to_recover.items():
    #         product_id_objects = self.items.get(product_id)
    #         if product_id_objects is not None:
    #             amount_in_the_warehouse_from_product_type = len(product_id_objects)
    #             if amount_required > amount_in_the_warehouse_from_product_type:
    #                 products_deleted = self.delete_products_from_product_id(product_id, amount_in_the_warehouse_from_product_type)
    #                 products += products_deleted # attention si y'a que un élément probleme avec liste peux être
    #             elif amount_required < amount_in_the_warehouse_from_product_type:
    #                 products_deleted = self.delete_products_from_product_id(product_id, amount_required)
    #                 products += products_deleted
    #
    #     product_sorted_by_weight = sorted(products, key=lambda product: product.weight, reverse=True)
    #     return product_sorted_by_weight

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