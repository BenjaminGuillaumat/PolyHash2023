import pytest

from polyparser import Game, parse_challenge
from services.Map import Map
from wrapper.GameWrapper import GameWrapper

class TestMap:

    @pytest.fixture(autouse=True)
    def run_before_and_after_tests(self, tmpdir):
        game: Game = parse_challenge()
        if Map._instance is not None:
            Map.reset(Map._instance)
        game_wrapper = GameWrapper(game)
        yield game_wrapper.map

    def test_map_is_completed(self, run_before_and_after_tests):
        map = run_before_and_after_tests
        assert map.height is not None
        assert map.width is not None
        assert map.orders is not None
        assert map.max_weight_drone is not None
        assert map.nb_drone is not None
        assert map.nb_warehouse is not None
        assert map.max_turn is not None
        assert map.turn == 0
        assert len(map.warehouses) > 0
        assert len(map.products) > 0

    def test_if_turn_increase(self, run_before_and_after_tests):
        map = run_before_and_after_tests
        map.increase_turn_by_one()
        assert map.turn == 1

    def test_if_turn_increase_by_n(self, run_before_and_after_tests):
        map = run_before_and_after_tests
        map.increase_turn_by(10)
        assert map.turn == 10