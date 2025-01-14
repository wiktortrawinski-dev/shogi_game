from enum import Enum


class Direction(Enum):
    """
    An enumeration of directions.
    """
    UP = -1
    DOWN = 1


class Player:
    """
    A class representing a player in a game.

    Attributes:
        name: The name of the player.
        direction: The direction the player is facing.
    """
    def __init__(self, name: str, direction: Direction):
        """
        Initializes a new Player object.

        Args:
            name: The name of the player.
            direction: The direction the player is facing.
        """
        self._name = name
        self._direction = direction

    @property
    def name(self):
        """
        Returns the name of the player.
        """
        return self._name

    @property
    def direction_value(self):
        """
        Returns the value of the player's direction.
        """
        return self._direction.value

    @property
    def direction_name(self):
        """
        Returns the name of the player's direction.
        """
        return self._direction.name

    @property
    def direction(self):
        """
        Returns the player's direction.
        """
        return self._direction

    def __str__(self):
        """
        Returns a string representation of the player.
        """
        return f'{self.name}'

    def __eq__(self, value):
        """
        Compares the player to another value.

        Returns True if the player's name is equal to the value, False otherwise.
        """
        if self.name == value:
            return True
        return False


if __name__ == '__main__':
    player1 = Player('Wiktor', Direction.UP)
    print(player1.direction_name)
