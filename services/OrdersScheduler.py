from entity.Drone import Drone
from services.Map import Map


class OrdersScheduler:
    """
    A class to manage and schedule orders.

    Attributes
    ----------
    _orders : list
        The list of orders to be processed
    """

    def __init__(self):
        self.map = Map()
        self._orders = self.map.orders
        self.setup_orders()

    # def setup_orders(self):
    #     drone = Drone(1) # setup current coords
    #     drone.current_location = (4, 1)
    #     for order in self._orders:
    #         while drone.current_weight < order.weight_of_order() and drone.current_weight < drone.max_weight:
    #             for warehouse in self.map.warehouses:
    #                 product_recover = self.map.get_product_from_order_at_warehouse(warehouse, order)
    #                 for product_id, products in product_recover.items():
    #                     drone.load(products[0].product_type_id, len(products), products[0]._weight)
    #         #
    #         #         drone.move_to_destination(wharehouse.coordinates)
    #         #         drone.move_to_destination((4,1))
    #         #         print(self.map.turn)

    def setup_orders(self):
        i = 0
        drone = Drone(1)
        drone.current_location = (4,1)
        for order in self._orders:
            while not order.is_completed():
                for warehouse in self.map.warehouses :
                    drone.move_to_destination(warehouse.coordinates)

                    products_to_load = self.map.get_product_from_order_at_warehouse(warehouse, order.items_to_recover)
                    #Décrémentation de item_to_recover

                    for k,v in products_to_load.items(): #k=2, v= le produit
                        product_recovered = len(v) # 1
                        order.items_to_recover[k] -= product_recovered
                        if product_recovered > 0:
                            warehouse.items[k].pop(0) # products deleted
                            if drone.can_load(k,product_recovered):
                                drone.load(k,product_recovered,products_to_load[k])
                                i += 1
                            else:
                                drone.move_to_destination(order.destination_coordinates)
                                drone.unload()
            drone.unload()

