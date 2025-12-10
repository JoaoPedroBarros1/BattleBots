from Final_Project.handlers.bot_implementations.coward_bot import CowardBot
from Final_Project.handlers.battlefield import Battlefield


def test_evaluate_cornered():
    bot = CowardBot([0, 0], 'A')
    bots = [bot, CowardBot([1, 1], 'B')]
    battlefield = Battlefield(2)
    
    move = bot.evaluate(bots, battlefield)

    best_moves = ((1, 0), (0, 1))
    
    assert move in best_moves


def test_evaluate_normal():
    bot = CowardBot([1, 1], 'A')
    bots = [bot, CowardBot([0, 0], 'B')]
    battlefield = Battlefield(3)
    
    move = bot.evaluate(bots, battlefield)

    best_moves = ((1, 0), (0, 1))
    
    assert move in best_moves