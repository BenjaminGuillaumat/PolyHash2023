import pytest

from entity.Drone import Drone
from polyparser import Game, parse_challenge
from services.Codec import Codec
from services.Map import Map
from wrapper.GameWrapper import GameWrapper


class TestDrone:

    @pytest.fixture(autouse=True)
    def run_before_and_after_tests(self, tmpdir):
        game: Game = parse_challenge()
        if Map._instance is not None:
            Map.reset(Map._instance)
        game_wrapper = GameWrapper(game)
        yield game_wrapper.map

    def test_product_type_0_is_equal_to_73(self, run_before_and_after_tests):
        map = run_before_and_after_tests
        assert map.product_type_with_weight[0] == 73

    def test_drone_can_load(self, run_before_and_after_tests):
        map = run_before_and_after_tests
        codec = Codec()
        drone = Drone(1, codec)
        self.load_drone(drone, map)
        assert len(drone.content) == 1

    def test_drone_can_deliver(self, run_before_and_after_tests):
        map = run_before_and_after_tests
        codec = Codec()
        drone = Drone(1, codec)
        self.load_drone(drone, map)
        assert len(drone.content) == 1
        drone.deliver(map.orders[0])
        assert len(drone.content) == 0

    def test_can_load_when_drone_is_empty(self, run_before_and_after_tests):
        codec = Codec()
        drone = Drone(1, codec)
        assert drone.can_load(0, 2)  # 73 * 2

    def test_can_not_load_when_drone_is_too_full_but_we_can_load_less(self, run_before_and_after_tests):
        codec = Codec()
        drone = Drone(1, codec)
        assert drone.can_load(0, 3) == (True, 2)

    def test_can_not_load_when_drone_is_full(self, run_before_and_after_tests):
        codec = Codec()
        drone = Drone(1, codec)
        drone.current_weight = 200
        assert drone.can_load(0, 1) == (False, None)

    def test_drone_can_fly(self, run_before_and_after_tests):
        codec = Codec()
        drone = Drone(1, codec)
        drone.current_location = (0, 0)
        drone.move_to_destination((2, 2))
        assert drone.current_location == (2, 2)

    def load_drone(self, drone, map):
        amount = 1
        first_warehouse = map.warehouses[0]
        product_id_2_from_first_warehouse = first_warehouse.items[2][0]
        assert drone.can_load(2, amount) == (True, 1)
        drone.load(product_id_2_from_first_warehouse.product_type_id, amount, [product_id_2_from_first_warehouse],
                   first_warehouse.coordinates)
