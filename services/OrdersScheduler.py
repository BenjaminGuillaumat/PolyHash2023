from entity.Drone import Drone
from services.Map import Map
from services.Codec import Codec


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
        drone = Drone(1)
        codec = Codec()
        drone.current_location = (4,1)
        for order in self._orders:
            while not order.is_completed():
                for warehouse in self.map.warehouses :
                    drone.move_to_destination(warehouse.coordinates)

                    products_to_load = self.map.get_product_from_order_at_warehouse(warehouse, order.items_to_recover)
                    #Décrémentation de item_to_recover

                    for k,v in products_to_load.items(): #k=2, v= le produit
                        product_recovered = len(v) # 1
                        if product_recovered > 0:
                            if drone.can_load(k,product_recovered):
                                order.items_to_recover[k] -= product_recovered
                                warehouse.items[k] = warehouse.items[k][slice(product_recovered, len(warehouse.items[k]))] # products deleted
                                print(products_to_load[k])
                                drone.load(k, product_recovered, products_to_load[k])
                                Codec.add_instruction(codec,"L",drone.drone_uuid,k,product_recovered,warehouse.coordinates)
                            else:
                                drone.move_to_destination(order.destination_coordinates)
                                print(drone.content)
                                Codec.add_instruction(codec, "D", drone.drone_uuid, drone.content, product_recovered,order.destination_coordinates)
                                drone.unload()
            drone.move_to_destination(order.destination_coordinates)
            Codec.add_instruction(codec, "D", drone.drone_uuid, drone.content, product_recovered,order.destination_coordinates)
            drone.unload() # faire attention
        # self.map.codec = codec.get_codec()

        self.map.codec = codec.get_codec()

    def return_codec(self):
        return self.map.codec


