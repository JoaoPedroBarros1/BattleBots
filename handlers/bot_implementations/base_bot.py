from ..battlefield import Battlefield

class BaseBot():
    """
    Base class for every bot.

    Attributes
    ----------
    MOVEMENT_OPTIONS : list[tuple[int, int]]
        Options that a bot to move.
    position : list[int]
        Absolute position of the bot inside the map.
        Can only have two integers inside it.
    icon: str
        Character used to represent the bot when drawn.
    """

    MOVEMENT_OPTIONS : tuple[tuple[int, int]] = \
        (
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        )
    
    def __init__(self, position: list[int], icon: str):
        """
        Constructor method for the bot.

        Parameters
        ----------
        position : list[int]
            Absolute position of the bot inside the map.
            Can only have two integers inside it.
        icon : str
            Character used to represent the bot when drawn.
        """

        if len(position) != 2:
            raise ValueError("Bot position must hold only two integers.")
        
        self.position = position
        self.icon = icon

    def evaluate(self, bots: list, 
                 battlefield: Battlefield) -> tuple[int, int]:
        """
        Base method for bot's decision of where to move.
        Doesn't have any implementation on its own.

        Parameters
        ----------
        bots : list[BaseBot]
            List of currently visible bots
        battlefield : Battlefield
            Map object

        Returns
        -------
        decision : tuple[int, int]
            Movement vector that the bot chose.
        """
        pass

    def move(self, movement: tuple[int, int]):
        """
        Moves the bot.

        Parameters
        ----------
        movement : tuple[int, int]
            Movement vector to be added.
        """
        
        self.position[0] += movement[0]
        self.position[1] += movement[1]

    def _get_closest_bots(self, bots: list) -> list:
        """
        Return a sorted list of the closest bots using Manhattan Distance.

        Parameters
        ----------
        bots : list[BaseBot]
            List of bots to be sorted

        Returns
        -------
        sorted_bots : list[BaseBot]
            Sorted list of the bots
        """
        if len(bots) < 2:
            return []

        sorted_bots = sorted(bots, key=lambda b: \
                             abs(b.position[0] - self.position[0]) \
                                + abs(b.position[1] - self.position[1])
                            )
        sorted_bots.remove(self)

        return sorted_bots
    
    def _get_available_moves(self, 
                             battlefield: Battlefield) -> list[tuple[int, int]]:
        """
        Gets all the available movement vectors taking into account
        the battlefield size.

        Parameters
        ----------
        battlefield : Battlefield
            The battlefield the bots are battling on

        Returns
        -------
        available_moves : list[tuple[int,int]]
            List of available moves the bot can make.
        """
        available_moves = list(self.MOVEMENT_OPTIONS)

        i = 0
        while i < len(available_moves):
            new_pos = self._new_pos(available_moves[i])
            if not battlefield.within_bounds(new_pos):
                available_moves.pop(i)
                i -= 1
            i += 1
            
        return available_moves

    def _new_pos(self, movement_vector: tuple[int, int]) -> tuple[int, int]:
        """
        Calculates the position the bot would end up
        applying the movement vector.

        Parameters
        ----------
        movement_vector : tuple[int, int]
            Movement vector with x and y changes

        Returns
        -------
        tuple[int, int]
            New position of the bot.
        """
        new_x = self.position[0] + movement_vector[0]
        new_y = self.position[1] + movement_vector[1]
        return (new_x, new_y)

    