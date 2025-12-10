from Final_Project.handlers.bot_implementations.base_bot import BaseBot
from Final_Project.handlers.battlefield import Battlefield


def test_move():
    temp_bot = BaseBot([0, 0], 'A')
    temp_bot.move((2, 0))
    temp_bot.move((0, 2))
    temp_bot.move((-1, 0))
    assert temp_bot.position == [1, 2]

def test_closest_bots_no_other_bots():
    temp_bot = BaseBot([0, 0], 'A')
    bots = [temp_bot]

    assert len(temp_bot._get_closest_bots(bots)) == 0


def test_closest_bots_valid():
    temp_bot = BaseBot([0, 0], 'A')
    bots = [temp_bot, BaseBot([1, 0], 'B'), BaseBot([0, 2], 'C')]

    assert len(temp_bot._get_closest_bots(bots)) == 2


def test_available_moves_all_available():
    temp_bot = BaseBot([1, 1], 'A')
    temp_map = Battlefield(3)
    available_moves = temp_bot._get_available_moves(temp_map)
    
    assert len(available_moves) == 4

    for move in available_moves:
        assert move in temp_bot.MOVEMENT_OPTIONS


def test_available_moves_side():
    temp_bot = BaseBot([2, 1], 'A')
    temp_map = Battlefield(3)
    available_moves = temp_bot._get_available_moves(temp_map)
    
    assert len(available_moves) == 3

    options = [(0, -1), (-1, 0), (0, 1)]

    for move in available_moves:
        assert move in options


def test_available_corner():
    temp_bot = BaseBot([2, 2], 'A')
    temp_map = Battlefield(3)
    available_moves = temp_bot._get_available_moves(temp_map)
    
    assert len(available_moves) == 2

    options = [(0, -1), (-1, 0)]

    for move in available_moves:
        assert move in options