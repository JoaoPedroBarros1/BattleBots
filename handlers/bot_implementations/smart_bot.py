from .base_bot import BaseBot
from .berserk_bot import BerserkBot
from .coward_bot import CowardBot
from .drunk_bot import DrunkBot
from ..battlefield import Battlefield
import random
from time import sleep

class SmartBot(BaseBot):
    """
    Smart bot that evaluates its best options ahead of time.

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
        Constructor method for the SmartBot.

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
        Evaluates its best option into the future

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

        # Dict to add the risk of going into a specific square
        # If there is no immediate threat, 
        risk_factor = {}
        for decision in decisions_list:
            risk_factor[decision] = 0

        # Evaluate each square's risk
        # CowardBot - 1 - Is usually harmless, may eliminate only when cornered
        # DrunkBot - 25 - Chance of being eliminated
        # BerserkBot - 100 - Avoid at all costs
        # UnknownThreats - 100 - Be extremely cautious
        for decision in decisions_list:
            for adjacent_vector in self.MOVEMENT_OPTIONS:
                initial_offset = self._new_pos(decision)
                predict_position = [initial_offset[0] + adjacent_vector[0],
                                   initial_offset[1] + adjacent_vector[1]]
                for bot in bots:
                    if bot.position != predict_position or bot is self:
                        continue

                    if type(bot) == BerserkBot:
                        risk_factor[decision] += 100
                    elif type(bot) == DrunkBot:
                        risk_factor[decision] += 25
                    elif type(bot) == CowardBot:
                        risk_factor[decision] += 1
                    else:
                        risk_factor[decision] += 100

        best_route = min(risk_factor, key = risk_factor.get)

        # If the risk is bigger than 0, it means the bot is in danger either
        # way, so just go with the best overall option.
        if risk_factor[best_route] > 0:
            return best_route
        
        # If this part has run, it means that this bot's life isn't
        # immediately on danger. Then, just go Berserk and hunt other down.

        # Get only the best moves that the bot can make, it'll be used to
        # evaluate if it can get closer to another more vulnerable bot.
        # k -> key, v -> value
        optimal_moves = [k for k, v in risk_factor.items() if v == 0]

        closest_bot = self._get_closest_bots(bots)[0]
        x_dist = closest_bot.position[0] - self.position[0]
        y_dist = closest_bot.position[1] - self.position[1]
        
        # Prioritize a path with the most distant axis
        if abs(y_dist) < abs(x_dist) and x_dist != 0:
            desired_direction = (x_dist // abs(x_dist), 0)
            if desired_direction in optimal_moves:
                return desired_direction
                
        elif abs(y_dist) > abs(x_dist) and y_dist != 0:
            desired_direction = (0, y_dist // abs(y_dist))
            if desired_direction in optimal_moves:
                return desired_direction

        desired_directions = []
        
        # Should only run if it's in a diagonal,
        # since both x_dist and y_dist are equal
        if y_dist != 0:
            up_or_down = (0, y_dist // abs(y_dist))
            if up_or_down in optimal_moves:
                desired_directions.append(up_or_down)

        if x_dist != 0:
            left_or_right = (x_dist // abs(x_dist), 0)
            if left_or_right in optimal_moves:
                desired_directions.append(left_or_right)          

        if len(desired_directions) > 0:
            return random.choice(desired_directions)
        
        # If the most optimal move is not available, then just get whatever
        # lets the bot stay alive
        return random.choice(optimal_moves)
