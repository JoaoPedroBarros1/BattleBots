from time import sleep
from IPython.display import clear_output

from .bot_implementations.base_bot import BaseBot
from .battlefield import Battlefield


class Game():
    """
    Orchestrates the game states and bot behavior.

    Attributes
    ----------
    battlefield : Battlefield
        Map object that the bots will battle on.
    bots : list[BaseBot]
        List of bots that will battle.
    idle_limit : int
        Limit of inactive rounds to be played.
    idle_time_cooldown : float
        Cooldown between rounds when nothing interesting happens.
    action_time_cooldown : float
        Cooldown between rounds when a bot is eliminated.
    """
    
    def __init__(self, 
                 battlefield: Battlefield,
                 bots: list[BaseBot],
                 idle_limit: int = 50, 
                 idle_time_cooldown: float = 0.2,
                 action_time_cooldown: float = 0.8):
        """
        Constructor for the Game class.

        Parameters
        ----------
        battlefield : Battlefield
            Battlefield object that the bots will battle on.
        bots : list[BaseBot]
            List of bots that will battle.
        idle_limit : int
            Limit of inactive rounds to be played. Defaults to 50.
        idle_time_cooldown : float
            Cooldown between rounds when nothing interesting happens.
            Defaults to 0.2.
        action_time_cooldown : float
            Cooldown between rounds when a bot is eliminated.
            Defaults to 0.8
        """
        self.battlefield = battlefield
        self.bots = bots
        self.idle_limit = idle_limit
        self.idle_time_cooldown = idle_time_cooldown
        self.action_time_cooldown = action_time_cooldown

    def start(self):
        """
        Starts the game and prints important actions.
        """        
        # Just an initial check to see if starting positions are valid
        for bot in self.bots:
            if not self.battlefield.within_bounds(bot.position):
                raise IndexError("Bot " + bot.icon + " out of bounds.")

            for other_bot in self.bots:
                if bot.position == other_bot.position \
                        and bot is not other_bot:
                    raise IndexError("Bot " + bot.icon
                                     + " and " + other_bot.icon \
                                     + " were in the same position.")

        idle_time = 0
        self.draw_board()
        sleep(1)

        # Main Loop
        while idle_time < self.idle_limit and len(self.bots) > 1:
            # Loop through each bot
            i : int = 0
            while i < len(self.bots):
                something_cool_happened : bool = False
                eliminated_bot_icon : str = ""

                # Does the bot's action and checks if it's valid
                bot : BaseBot = self.bots[i]
                bot_move: list[int] = bot.evaluate(self.bots, self.battlefield)
                new_pos: list[int] = [
                    bot.position[0] + bot_move[0],
                    bot.position[1] + bot_move[1]
                ]
                # Rerolls if move was invalid to get another one.
                if not self.battlefield.within_bounds(new_pos):
                    i += 1
                    continue

                # Check if there are any collisions
                j : int = 0
                while j < len(self.bots):
                    if self.bots[j].position == new_pos \
                            and i != j:
                        something_cool_happened = True
                        idle_time = 0
                        
                        eliminated_bot = self.bots.pop(j)
                        eliminated_bot_icon = eliminated_bot.icon
                        # This is just to prevent some shenanigans where
                        # it will skip a bot because its index got subtracted.
                        if j < i:
                            i -= 1
                        break
                    
                    j += 1
                        
                    
                bot.move(bot_move)
                
                self.draw_board()
                if something_cool_happened:
                    print("Bot " + self.bots[i].icon + " eliminated Bot "
                         + eliminated_bot_icon + ".")
                    sleep(self.action_time_cooldown)
                else:
                    sleep(self.idle_time_cooldown)

                i += 1
            
            idle_time += 1

        if len(self.bots) == 1:
            print("Bot " + self.bots[0].icon + " has won the match!")
        else:
            print("Time limit exceeded: the game is a draw.")

    def draw_board(self):
        """
        Prints a new board onto the console.
        """
        clear_output(True)

        map_arr: list[list[str]] = self.battlefield.draw()
        for bot in self.bots:
            map_arr[bot.position[1]][bot.position[0]] = bot.icon

        for row in map_arr:
            print(" ".join(row))
