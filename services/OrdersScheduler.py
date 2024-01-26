from entity.Drone import Drone
from services.Codec import Codec
from services.Map import Map


class OrdersScheduler:
    """
    A class to manage and schedule orders.

    Attributes
    ----------
    map = Map
        A map representing the game.
        The map is a singleton.
    _orders : list
        The list of orders to be processed
    """

    def __init__(self):
        self.map = Map()
        self._orders = self.map.orders

    def drone_creation(self, codec):
        drones = []
        for drone_id in range(self.map.nb_drone):
            new_drone = Drone(drone_id, codec)
            new_drone.current_location = self.map.warehouses[0].coordinates
            drones.append(new_drone)
        return drones

    def visit_next_warehouse(self, current_warehouse, warehouse_to_go_id, warehouse_to_visit):
        if warehouse_to_go_id < len(warehouse_to_visit):
            warehouse_to_go_id += 1
            current_warehouse = warehouse_to_visit[warehouse_to_go_id]
        return current_warehouse, warehouse_to_go_id

    def complete_order(self, drone, order, warehouse_to_visit):
        """ A drone takes care of completing an order """
        warehouse_to_go_id = 0
        current_warehouse = warehouse_to_visit[warehouse_to_go_id]
        while not order.is_completed(order.items_to_recover):
            drone.move_to_destination(current_warehouse.coordinates)
            if current_warehouse.is_product_interesting(order):
                products_to_load = current_warehouse.get_product_for_completing_the_order(order)
                if products_to_load is not None:
                    for product_type_id, products in products_to_load.items():
                        can_load, amount = drone.can_load(product_type_id, len(products))
                        if can_load:
                            drone.load(product_type_id, amount, products[:amount], current_warehouse.coordinates)
                            order.items_to_recover[product_type_id] -= amount
                            current_warehouse.delete_products_from_product_id(product_type_id, amount)
                        else:
                            drone.move_to_destination(order.destination_coordinates)
                            drone.deliver(order)
                            drone.move_to_destination(current_warehouse.coordinates)
                else:
                    current_warehouse, warehouse_to_go_id = self.visit_next_warehouse(current_warehouse, warehouse_to_go_id, warehouse_to_visit)
            else:
                current_warehouse, warehouse_to_go_id = self.visit_next_warehouse(current_warehouse, warehouse_to_go_id, warehouse_to_visit)
        drone.move_to_destination(order.destination_coordinates)
        drone.deliver(order)
    def setup_orders(self, order_optimisation_parameter, warehouse_optimisation_parameter):
        codec = Codec()
        drones = self.drone_creation(codec)

        order_list = self.map.select_the_right_order_optimisation(order_optimisation_parameter)
        nb_chapters = int(len(order_list) / self.map.nb_drone)  # one chapter represents the fact that each drone delivered an order.
        start_chapter_id = 0
        for chapter in range(nb_chapters):
            for drone in drones:
                warehouse_to_visit = self.map.select_the_right_warehouse_optimisation(warehouse_optimisation_parameter, order_list[start_chapter_id + drone.drone_uuid])
                self.complete_order(drone, order_list[start_chapter_id + drone.drone_uuid],warehouse_to_visit)
            start_chapter_id += self.map.nb_drone

        self.map.codec = codec.get_challenge_answer()
        return codec.nb_action, codec.get_challenge_answer()
