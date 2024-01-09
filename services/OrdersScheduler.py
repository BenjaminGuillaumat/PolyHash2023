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

    def setup_orders(self):
        drone = Drone(1) # setup current coords
        drone.current_location = (4, 1)
        for order in self._orders:
            while drone.current_weight < order.weight_of_order() and drone.current_weight < drone.max_weight:
                for wharehouse in self.map.warehouses :
                    drone.move_to_destination(wharehouse.coordinates)
                    drone.move_to_destination((4,1))
                    print(self.map.turn)
