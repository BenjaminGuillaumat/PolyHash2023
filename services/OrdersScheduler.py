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

    def setup_orders(self): # buzy challenge : Cannot load 1 P220 in D1[181kg,5]: too heavy
        drone = Drone(1)
        codec = Codec()
        drone.current_location = (4,1)
        for order in self._orders:
            while not order.is_completed() and self.map.turn < self.map.max_turn:
                for warehouse in self.map.warehouses :
                    drone.move_to_destination(warehouse.coordinates)

                    products_to_load = self.map.get_product_from_order_at_warehouse(warehouse, order.items_to_recover)
                    #Décrémentation de item_to_recover

                    for k,v in products_to_load.items(): #k=2, v= le produit
                        product_recovered = len(v) # 1 PROBLEME ICI AVEC K = 395 (dans warehouse 5) et ORDER N 108
                        if product_recovered > 0:
                            if drone.can_load(k,product_recovered):
                                order.items_to_recover[k] -= product_recovered
                                warehouse.items[k] = warehouse.items[k][slice(product_recovered, len(warehouse.items[k]))] # products deleted
                                codec.add_instruction("L",drone.drone_uuid,k,product_recovered,warehouse.coordinates)
                                drone.load(k, product_recovered, products_to_load[k])
                            # elif drone.can_load(k,1):
                            #     order.items_to_recover[k] -= 1
                            #     warehouse.items[k] = warehouse.items[k][slice(1, len(warehouse.items[k]))] # products deleted
                            #     drone.load(k, 1, products_to_load[k])
                            #     codec.add_instruction("L", drone.drone_uuid, k, product_recovered,warehouse.coordinates)
                            else:
                                drone.move_to_destination(order.destination_coordinates)
                                codec.add_instruction("D", drone.drone_uuid, drone.content, None,order.destination_coordinates)
                                drone.unload()
            drone.move_to_destination(order.destination_coordinates)
            codec.add_instruction("D", drone.drone_uuid, drone.content, None, order.destination_coordinates)
            drone.unload() # faire attention

        self.map.codec = codec.get_challenge_answer()
        return codec.nb_action

    def return_challenge_answer(self):
        return self.map.codec