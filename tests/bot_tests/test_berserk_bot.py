from Final_Project.handlers.bot_implementations.berserk_bot import BerserkBot
from Final_Project.handlers.battlefield import Battlefield


def test_evaluate():
    bot = BerserkBot([0, 0], 'A')
    bots = [bot, BerserkBot([1, 1], 'B')]
    battlefield = Battlefield(2)
    
    move = bot.evaluate(bots, battlefield)

    best_moves = ((1, 0), (0, 1))
    
    assert move in best_moves