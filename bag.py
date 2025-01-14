from player import Player
from piece import Pawn, Lance, Knight, SilverGeneral, GoldGeneral, Bishop, Rook


class GameBag:
    """
    A class representing a bag of pieces for a player in a Shogi game.

    Attributes:
        _player: The player associated with this bag.
        content: A list of tuples, where each tuple represents a type of piece
        and its current count in the bag.
    """
    def __init__(self, player: Player):
        """
        Initializes a new GameBag instance.

        Args:
            player: The player associated with this bag.
        """
        self._player = player
        self.content = [[Lance(None, None, self.player), 0],
                        [Knight(None, None, self.player), 0],
                        [SilverGeneral(None, None, self.player), 0],
                        [GoldGeneral(None, None, self.player), 0],
                        [Bishop(None, None, self.player), 0],
                        [Rook(None, None, self.player), 0],
                        [Pawn(None, None, self.player), 0]]

    @property
    def player(self):
        """
        Returns the player associated with this bag.
        """
        return self._player

    def add_piece(self, piece):
        """
        Adds a piece to the bag.

        Args:
            piece: The piece to add.
        """
        if str(piece) != 'None':
            if piece.is_promoted():
                piece = piece.downgrade()
            for item in self.content:
                if str(piece) == str(item[0]):
                    item[1] += 1

    def remove_piece(self, piece):
        """
        Removes a piece from the bag.

        Args:
            piece: The piece to remove.
        """
        for item in self.content:
            if str(piece) == str(item[0]):
                item[1] -= 1
