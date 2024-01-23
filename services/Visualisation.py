import matplotlib.patches as patches
import matplotlib.pyplot as plt

from services.Map import Map


class Visualisation:
    def __init__(self, size):
        self.size = size
        self.fig, self.axs = plt.subplots(size, size, figsize=(10, 10))
        self._map = Map()
        self._configure_grid()

    def _configure_grid(self):
        for i in range(self.size):
            for j in range(self.size):
                # Ajuster les marques et les étiquettes des axes
                if i == self.size - 1:  # Afficher les étiquettes des abscisses seulement sur la dernière ligne
                    self.axs[i, j].set_xticks([0.5])
                    self.axs[i, j].set_xticklabels([j], ha='center')
                else:
                    self.axs[i, j].set_xticks([])

                if j == 0:  # Afficher les étiquettes des ordonnées seulement sur la première colonne
                    self.axs[i, j].set_yticks([0.5])
                    self.axs[i, j].set_yticklabels([i], va='center')
                else:
                    self.axs[i, j].set_yticks([])

                # Ajouter une bordure
                self.axs[i, j].add_patch(patches.Rectangle((0, 0), 1, 1, fill=False, edgecolor='green', lw=2))

                self.axs[i, j].set_aspect('equal')

        for warehouse in self._map.warehouses:
            warehouse_coords = warehouse.coordinates
            self.axs[warehouse_coords[0], warehouse_coords[1]].text(0.5, 0.5, str(f"W{warehouse.warehouse_uuid}"),
                                                                    fontsize=12, ha='center', va='center', color='blue')
        for order in self._map.orders:
            order_coords = order.destination_coordinates
            self.axs[order_coords[0], order_coords[1]].text(0.5, 0.5, str(f"O{order.order_uuid}"), fontsize=12,
                                                            ha='center', va='center', color='red')

    plt.tight_layout()

    def show(self):
        plt.show()
