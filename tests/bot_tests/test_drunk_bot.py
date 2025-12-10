from Final_Project.handlers.bot_implementations.drunk_bot import DrunkBot
from Final_Project.handlers.battlefield import Battlefield


def test_evaluate():
    bot = DrunkBot([0, 0], 'A')
    battlefield = Battlefield(2)
    
    move = bot.evaluate([], battlefield)
    
    assert move in bot.MOVEMENT_OPTIONS