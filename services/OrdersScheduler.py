from entity.Drone import Drone
from services.Codec import Codec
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

    def drone_creation(self, codec):
        drones = []
        for drone_id in range(self.map.nb_drone):
            new_drone = Drone(drone_id,codec)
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
        #warehouse_to_visit = self.map.get_warehouses_to_visit(order)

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
                    current_warehouse, warehouse_to_go_id = self.visit_next_warehouse(current_warehouse,warehouse_to_go_id, warehouse_to_visit)
            else:
                current_warehouse, warehouse_to_go_id = self.visit_next_warehouse(current_warehouse, warehouse_to_go_id, warehouse_to_visit)
        drone.move_to_destination(order.destination_coordinates)
        drone.deliver(order)

    def setup_orders(self, order_optimisation_parameter, warehouse_optimisation_parameter):
        codec = Codec()
        drones = self.drone_creation(codec)

        order_list = self.map.choose_optimisation(order_optimisation_parameter)
        """
            Vous venez de lancer le programme avec une optimisation par défaut (dynamique).
            Vous pouvez choisir une optimisation selon la documentation suivante, ce qui vous permettra d'atteindre les meilleurs
            scores sur les 4 problèmes proposés.
            Il vous suffit de préciser dans les paramètres de la méthode appelée à la ligne 72 du fichier OrdersScheduler.py
            les optimisations souhaitées :
            
            "SO<n>" : Créer des sous commandes permettant de livrer une seule commande avec plusieurs drones si celle-ci est trop importante. <n> Représente la taille d'un order à partir duquel il devient "concéquent" 
            
            "ONW": Optimisé pour le problème D. Les drones livrent les commandes dans l'ordre croissant des commandes les plus proche du warehouse 

            "LW": Les drones livrent les commandes dans l'ordre croissant des commandes les plus légères en fonction de leurs poids.

            "LP": Les drones livrent les commandes dans l'ordre croissant des commandes comportant le moins de produit au total.
                
            "NP": Les drones livrent les commandes dans l'ordre croissant des commandes comportant le moins de type de produits différents.
        
            Les optimisations "SO" et "ONW" sont à utilisé seules. Pour "LW", "LP" et "NP", il vous ai possible de créer les combinaisons que vous souhaitez en les séparant par des /.
            Exemples: LW/LP ou LP/LW/NP
            
            Voici les meilleurs optimisations pour chacuns des trois challenges proposés :
                
                - b_busy_day : "SO16 WIA"
                - c_redudancy : "SO11 W"
                - d_mother_of_all_warehouses : ""
        """

        nb_chapters = int(len(order_list) / self.map.nb_drone)  # one chapter represents the fact that each drone delivered an order.
        start_chapter_id = 0
        for chapter in range(nb_chapters):  # Chaque drone d'uuid i s'occupe des commandes d'uuid i
            for drone in drones:
                warehouse_to_visit = self.map.choose_warehouse(warehouse_optimisation_parameter, order_list[start_chapter_id + drone.drone_uuid])
                self.complete_order(drone, order_list[start_chapter_id + drone.drone_uuid],warehouse_to_visit)
            start_chapter_id += self.map.nb_drone

        self.map.codec = codec.get_challenge_answer()
        return codec.nb_action, codec.get_challenge_answer()
