import argparse

import pytest

from entity.Drone import Drone
from polyparser import Game, parse_challenge
from services.Codec import Codec
from services.Map import Map
from wrapper.GameWrapper import GameWrapper


class TestDrone:

    @pytest.fixture(autouse=True)
    def run_before_and_after_tests(self, tmpdir):
        """Fixture to execute asserts before and after a test is run"""
        game: Game = parse_challenge('C:\\Users\\fmaub\\Downloads\\polyhash2023\\polyhash2023\\challenges\\b_busy_day.in')
        game_wrapper = GameWrapper(game)
        yield  # this is where the testing happens

    def test_can_load_when_drone_is_empty(self, *args):
        map = Map()
        codec = Codec()
        drone = Drone(1, codec)
        # print(map.product_type_with_weight[1])
        assert drone.can_load(1, 1)

    def test_happy(self):
        assert True is True
