from typing import Optional


class Battlefield():
    """
    Represents the map and its borders.

    Attributes
    ----------
    height : int
        Height of the map.
    width : int
        Width of the map.
    """
    def __init__(self, height: int, width: Optional[int] = None):
        """
        Constructor method for the map.

        Parameters
        ----------
        height : int
            Defines the height of the map.
        width : int, optional
            Defines the width of the map. Defaults to same value as height.

        Raises
        ------
        ValueError: If width or height is negative or zero.
        """
        
        if width is None:
            width = height

        if width <= 0:
            raise ValueError("Map width must be a positive, non-zero number.")
                             
        if height <= 0:
            raise ValueError("Map height must be a positive, non-zero number.")
        
        self.width = width
        self.height = height

    
    def within_bounds(self, position: list[int]) -> bool:
        """
        Checks if a given position is within the bounds of the map.
        Includes 0, excludes border width/height values.

        Parameters
        ----------
        position : list[int]
            Position of the object.
            Must be of size 2, otherwise immediately returns False.

        Returns
        -------
        bool:
            True if within map boundaries, False if not.
        """
        if len(position) != 2:
            return False

        if not (0 <= position[0] < self.width):
            return False

        if not (0 <= position[1] < self.height):
            return False

        return True


    def draw(self) -> list[list[str]]:
        """
        Creates a matrix of dots to represent the map.

        Returns
        -------
        list[list[str]]
            Matrix of dots of size width x height.
        """

        # This is just a double list comprehension
        full_map : list[list[str]] = [
            ["." for x in range(self.width)]
                for y in range (self.height)
        ]
        return full_map