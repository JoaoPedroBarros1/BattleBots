from .base_bot import BaseBot
from ..battlefield import Battlefield
import random

class CowardBot(BaseBot):
    """
    Coward that always flees.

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
        Constructor method for the CowardBot.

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
        Always moves away from the closest bot. If there are no bots,
        just moves randomly.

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
        
        closest_bot = self._get_closest_bots(bots)[0]
        x_dist = closest_bot.position[0] - self.position[0]
        y_dist = closest_bot.position[1] - self.position[1]
        
        worst_moves = []
        if y_dist != 0:
            worst_moves.append((0, y_dist // abs(y_dist)))

        if x_dist != 0:
            worst_moves.append((x_dist // abs(x_dist), 0))          

        for move in worst_moves:
            if move in decisions_list and len(decisions_list) > 1:
                decisions_list.remove(move)
        
        decision = random.choice(decisions_list)

        return decision
