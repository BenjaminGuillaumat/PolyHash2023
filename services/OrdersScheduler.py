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

    # def setup_orders(self): # buzy challenge : Cannot load 1 P220 in D1[181kg,5]: too heavy
    #     codec = Codec()
    #     drone = Drone(1, codec)
    #     drone.current_location = (4,1)
    #     # surement mettre le while au dessus à voir comment faire
    #     for order in self._orders:
    #         while not order.is_completed(order.items_to_recover) and not self.map.turn_number_exceeded():
    #             for warehouse in self.map.warehouses:
    #                 drone.move_to_destination(warehouse.coordinates)
    #                 products_to_load = self.map.get_product_from_order_at_warehouse(warehouse, order.items_to_recover, order.order_uuid)
    #                 for k,v in products_to_load.items(): #k=2, v= le produit
    #                     product_recovered = len(v) # 1 PROBLEME ICI AVEC K = 395 (dans warehouse 5) et ORDER N 108
    #                     if product_recovered > 0:
    #                         if drone.can_load(k,product_recovered):
    #                             order.items_to_recover[k] -= product_recovered
    #                             warehouse.items[k] = warehouse.items[k][slice(product_recovered, len(warehouse.items[k]))] # products deleted
    #                             drone.load(k, product_recovered, products_to_load[k], warehouse.coordinates)
    #                         # elif drone.can_load(k,1):
    #                         #     order.items_to_recover[k] -= 1
    #                         #     warehouse.items[k] = warehouse.items[k][slice(1, len(warehouse.items[k]))] # products deleted
    #                         #     drone.load(k, 1, products_to_load[k])
    #                         #     codec.add_instruction("L", drone.drone_uuid, k, product_recovered,warehouse.coordinates)
    #                         else:
    #                             drone.move_to_destination(order.destination_coordinates)
    #                             drone.unload(order)
    #         # if not self.map.turn_number_exceeded():
    #         drone.move_to_destination(order.destination_coordinates)
    #         drone.unload(order) # faire attention

    def Drone_creation(self, codec):
        """Création of drones"""
        drones = []
        for drone_id in range(self.map.nb_drone):
            new_drone = Drone(drone_id,codec)
            new_drone.current_location = self.map.warehouses[0].coordinates
            drones.append(new_drone)
        return drones

    def Complete_order(self, drone, order):
        """ A drone takes care of completing an order """
        warehouse_to_visit = self.map.get_warehouses_to_visit(order)
        #warehouse_to_visit = self.map.warehouses

        warehouse_to_go_id = 0
        while not order.is_completed(order.items_to_recover):
            drone.move_to_destination(warehouse_to_visit[warehouse_to_go_id].coordinates)
            if warehouse_to_visit[warehouse_to_go_id].is_product_interesting(order):
                products_to_load = warehouse_to_visit[warehouse_to_go_id].get_product_from_order_at_warehouse(order, order.order_uuid)
                if len(products_to_load) > 0:
                    for product_type_id, products in products_to_load.items():
                        can_load = drone.can_load(product_type_id, len(products))
                        if can_load[0]:
                            # attenntionnnn
                            drone.load(product_type_id, can_load[1], products[:can_load[1]],warehouse_to_visit[warehouse_to_go_id].coordinates) # load(self, product_type_id: int, amount: int, products: list, warehouse_location: tuple = None):
                            order.items_to_recover[product_type_id] -= can_load[1]
                            warehouse_to_visit[warehouse_to_go_id].delete_products_from_product_id(product_type_id, can_load[1])
                        else:
                            drone.move_to_destination(order.destination_coordinates)
                            drone.unload(order)
                            drone.move_to_destination(warehouse_to_visit[warehouse_to_go_id].coordinates)
                else:
                    if warehouse_to_go_id < len(warehouse_to_visit):
                        warehouse_to_go_id += 1
            else:
                if warehouse_to_go_id < len(warehouse_to_visit):
                    warehouse_to_go_id += 1

        drone.move_to_destination(order.destination_coordinates)
        drone.unload(order)


    def return_challenge_answer(self):
        """ Return the challenge answer """
        return self.map.codec

    def setup_orders(self):
        codec = Codec()
        drones = self.Drone_creation(codec)

        # self.map.nb_orders à mettre en int et non en liste dans le parsing
        nb_chapters = int(self.map.nb_orders / self.map.nb_drone)  # one chapter represents the fact that each drone delivered an order.
        start_chapter = 0
        for chapter in range(nb_chapters):  # Chaque drone d'uuid i s'occupe des commandes d'uuid i
            for drone in drones:
                self.Complete_order(drone, self.map.orders[start_chapter+drone.drone_uuid])
            start_chapter += self.map.nb_drone

        self.map.codec = codec.get_challenge_answer()
        return codec.nb_action, codec.get_challenge_answer()