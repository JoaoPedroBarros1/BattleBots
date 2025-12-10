from Final_Project.handlers.bot_implementations.smart_bot import SmartBot
from Final_Project.handlers.bot_implementations.berserk_bot import BerserkBot
from Final_Project.handlers.battlefield import Battlefield


def test_evaluate_choice_berserk():
    """
    Used to evaluate what choice the Smartbot chooses when three paths are
    a threat and there is only one available
    """
    bot = SmartBot([1, 1], 'A')
    bots = [bot, BerserkBot([2, 2], 'B'), BerserkBot([2, 0], 'C')]
    battlefield = Battlefield(3)
    
    move = bot.evaluate(bots, battlefield)
    
    assert move == (-1, 0)