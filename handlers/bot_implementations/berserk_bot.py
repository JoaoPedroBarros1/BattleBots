from .base_bot import BaseBot
from ..battlefield import Battlefield
import random

class BerserkBot(BaseBot):
    """
    Berserk that always seeks its nearest target.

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
        Constructor method for the BerserkBot.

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
        Always moves towards the closest bot. If there is more than one
        option, chooses a random one.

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
        closest_bot = self._get_closest_bots(bots)[0]
        x_dist = closest_bot.position[0] - self.position[0]
        y_dist = closest_bot.position[1] - self.position[1]
        
        berserkest_moves = []
        # Prioritizes a path with the most distant axis
        if abs(y_dist) < abs(x_dist):
            return (x_dist // abs(x_dist), 0)
        elif abs(y_dist) > abs(x_dist):
            return (0, y_dist // abs(y_dist))

        # Should only run if it's in a diagonal,
        # since both x_dist and y_dist are equal
        if y_dist != 0:
            berserkest_moves.append((0, y_dist // abs(y_dist)))

        if x_dist != 0:
            berserkest_moves.append((x_dist // abs(x_dist), 0))          
        
        decision = random.choice(berserkest_moves)

        return decision
