from Final_Project.handlers.game import Game
from Final_Project.handlers.battlefield import Battlefield
from Final_Project.handlers.bot_implementations.drunk_bot import DrunkBot


def test_bots_same_position():
    try:
        temp_map = Battlefield(1)
        temp_bots = [DrunkBot([0, 0], 'A'), DrunkBot([0, 0], 'B')]
        game = Game(temp_map, temp_bots)
        game.start()
        assert False
    except IndexError:
        assert True


def test_bot_out_of_bounds():
    try:
        temp_map = Battlefield(1)
        temp_bots = [DrunkBot([0, 0], 'A'), DrunkBot([1, 0], 'B')]
        game = Game(temp_map, temp_bots)
        game.start()
        assert False
    except IndexError:
        assert True