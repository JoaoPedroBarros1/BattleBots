from .base_bot import BaseBot
from ..battlefield import Battlefield
import random

class DrunkBot(BaseBot):
    """
    Drunk that randomly walks around.

    Attributes
    ----------
    MOVEMENT_OPTIONS : list[tuple[int, int]]
        Movement vectors that a bot can do.
    position : list[int]
        Absolute position of the bot inside the map.
        Can only have two integers inside it.
    icon: str
        Character used to represent the bot when drawn.
    """
    
    def __init__(self, position: list[int], icon: str):
        """
        Constructor method for the DrunkBot.

        Parameters
        ----------
        position : list[int]
            Absolute position of the bot inside the map.
            Can only have two integers inside it.
        icon : str
            Character used to represent the bot when drawn.
        """
        super().__init__(position, icon)

    def evaluate(self, bots: list[BaseBot], 
                 battlefield: Battlefield) -> tuple[int, int]:
        """
        Chooses a random option to move towards without any other discretion.

        Parameters
        ----------
        bots : list[BaseBot]
            List of visible enemies in the battlefield
        battlefield : Battlefield
            Map object

        Returns
        -------
        decision : tuple[int, int]
            Movement vector that the bot chose.
        """
        decisions_list = self._get_available_moves(battlefield)
        
        decision = random.choice(decisions_list)
        return decision
