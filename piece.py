from player import Player, Direction


class Piece:
    """
    Base class for all pieces in the game.

    Attributes:
        col (int): Column position of the piece on the board.
        row (int): Row position of the piece on the board.
        owner (Player): Player who owns the piece.
    """
    def __init__(self, col: int, row: int, owner: Player):
        """
        Initializes a new Piece object.

        Args:
            col (int): Column position of the piece on the board.
            row (int): Row position of the piece on the board.
            owner (Player): Player who owns the piece.
        """
        self._col = col
        self._row = row
        self._owner = owner

    @property
    def col(self):
        """
        Gets the column position of the piece.

        Returns:
            int: Column position of the piece.
        """
        return self._col

    @col.setter
    def col(self, value):
        """
        Sets the column position of the piece.

        Args:
            value (int): New column position of the piece.
        """
        self._col = value

    @property
    def row(self):
        """
        Gets the row position of the piece.

        Returns:
            int: Row position of the piece.
        """
        return self._row

    @row.setter
    def row(self, value):
        """
        Sets the row position of the piece.

        Args:
            value (int): New row position of the piece.
        """
        self._row = value

    @property
    def owner(self):
        """
        Gets the player who owns the piece.

        Returns:
            Player: Player who owns the piece.
        """
        return self._owner

    def image_path(self):
        """
        Gets the path to the image of the piece.

        Returns:
            str: Path to the image of the piece.
        """
        return f'assets/{str(self)}.png'

    def check_move_filter(self, tab_of_moves):
        """
        Filters out invalid moves from a list of possible moves.

        Args:
            tab_of_moves (list): List of possible moves.

        Returns:
            list: List of valid moves.
        """
        return [move for move in tab_of_moves
                if move[0] <= 9 and move[0] >= 1
                and move[1] <= 9 and move[1] >= 1]

    def __eq__(self, value):
        """
        Checks if two pieces are equal.

        Args:
            value (Piece): Piece to compare to.

        Returns:
            bool: True if the pieces are equal, False otherwise.
        """
        return (self.row == value.row
                and self.col == value.col
                and str(self) == str(value)
                and self.owner == value.owner)


class Pawn(Piece):
    """
    Represents a Pawn piece in the game.
    """
    def __init__(self, col: int, row: int, owner: Player):
        """
        Initializes a new Pawn object.

        Args:
            col (int): Column position of the Pawn.
            row (int): Row position of the Pawn.
            owner (Player): Player who owns the Pawn.
        """
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        """
        Checks if the given move is valid for the Pawn.

        Args:
            x (int): Target column.
            y (int): Target row.

        Returns:
            bool: True if the move is valid, False otherwise.
        """
        possible_moves = [(self.col, self.row + self.owner.direction_value)]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        """
        Checks if the Pawn can be promoted.

        Returns:
            bool: True because Pawn can be promoted.
        """
        return True

    def promote(self):
        """
        Promotes the Pawn to a PromotedPawn.

        Returns:
            PromotedPawn: Promoted version of the Pawn.
        """
        return PromotedPawn(self.col, self.row, self.owner)

    def is_promoted(self):
        """
        Checks if the Pawn is already promoted.

        Returns:
            bool: False because Pawn is not promoted.
        """
        return False

    def __str__(self):
        """
        Returns the string representation of the Pawn.

        Returns:
            str: 'Pawn'
        """
        return 'Pawn'


class Knight(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        possible_moves = [(self.col - 1, self.row + 2 * self.owner.direction_value),
                          (self.col + 1, self.row + 2 * self.owner.direction_value)]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return True

    def promote(self):
        return PromotedKnight(self.col, self.row, self.owner)

    def is_promoted(self):
        return False

    def __str__(self):
        return 'Knight'


class SilverGeneral(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        possible_moves = [(self.col - 1, self.row + 1),
                          (self.col - 1, self.row - 1),
                          (self.col, self.row + self.owner.direction_value),
                          (self.col + 1, self.row + 1),
                          (self.col + 1, self.row - 1)]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return True

    def promote(self):
        return PromotedSilver(self.col, self.row, self.owner)

    def is_promoted(self):
        return False

    def __str__(self):
        return 'Silver General'


class GoldGeneral(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)
        GoldGeneral.__name__ = 'Gold General'

    def check_move(self, x, y):
        possible_moves = [(self.col - 1, self.row + self.owner.direction_value),
                          (self.col - 1, self.row),
                          (self.col, self.row + 1),
                          (self.col, self.row - 1),
                          (self.col + 1, self.row + self.owner.direction_value),
                          (self.col + 1, self.row)]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return False

    def __str__(self):
        return 'Gold General'


class King(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        possible_moves = [(self.col - 1, self.row + 1),
                          (self.col - 1, self.row),
                          (self.col - 1, self.row - 1),
                          (self.col, self.row + 1),
                          (self.col, self.row - 1),
                          (self.col + 1, self.row + 1),
                          (self.col + 1, self.row),
                          (self.col + 1, self.row - 1)]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return False

    def __str__(self):
        return 'King'


class Lance(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        if self.owner.direction == Direction.DOWN:
            possible_moves = [(self.col, row) for row in range(self.row, 10)]
        else:
            possible_moves = [(self.col, row) for row in range(self.row, 0, -1)]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return True

    def promote(self):
        return PromotedLance(self.col, self.row, self.owner)

    def is_promoted(self):
        return False

    def __str__(self):
        return 'Lance'


class Rook(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        possible_moves = [(self.col, row) for row in range(1, 10)]
        possible_moves += [(col, self.row) for col in range(1, 10)]
        possible_moves.remove((self.col, self.row))
        possible_moves.remove((self.col, self.row))
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return True

    def promote(self):
        return PromotedRook(self.col, self.row, self.owner)

    def is_promoted(self):
        return False

    def __str__(self):
        return 'Rook'


class Bishop(Piece):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        possible_moves = [(self.col + i, self.row + i)
                          for i in range(1, 10 - max(self.col, self.row))]
        possible_moves += [(self.col + i, self.row - i)
                          for i in range(1, 10 - max(self.col, 10 - self.row))]
        possible_moves += [(self.col - i, self.row - i)
                          for i in range(1, 10 - max(10 - self.col, 10 - self.row))]
        possible_moves += [(self.col - i, self.row + i)
                          for i in range(1, 10 - max(10 - self.col, self.row))]
        possible_moves = super().check_move_filter(possible_moves)
        return (x, y) in possible_moves

    def is_promotion_possible(self):
        return True

    def promote(self):
        return PromotedBishop(self.col, self.row, self.owner)

    def is_promoted(self):
        return False

    def __str__(self):
        return 'Bishop'


class PromotedKnight(GoldGeneral):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return True

    def downgrade(self):
        return Knight(self.col, self.row, self.owner)

    def __str__(self):
        return 'Promoted Knight'


class PromotedLance(GoldGeneral):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return True

    def downgrade(self):
        return Lance(self.col, self.row, self.owner)

    def __str__(self):
        return 'Promoted Lance'


class PromotedPawn(GoldGeneral):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return True

    def downgrade(self):
        return Pawn(self.col, self.row, self.owner)

    def __str__(self):
        return 'Promoted Pawn'


class PromotedSilver(GoldGeneral):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return True

    def downgrade(self):
        return SilverGeneral(self.col, self.row, self.owner)

    def __str__(self):
        return 'Promoted Silver General'


class PromotedRook(Rook, King):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        return (Rook.check_move(self, x, y) or King.check_move(self, x, y))

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return True

    def downgrade(self):
        return Rook(self.col, self.row, self.owner)

    def __str__(self):
        return 'Promoted Rook'


class PromotedBishop(Bishop, King):
    def __init__(self, col, row, owner):
        super().__init__(col, row, owner)

    def check_move(self, x, y):
        return (Bishop.check_move(self, x, y) or King.check_move(self, x, y))

    def is_promotion_possible(self):
        return False

    def is_promoted(self):
        return True

    def downgrade(self):
        return Bishop(self.col, self.row, self.owner)

    def __str__(self):
        return 'Promoted Bishop'
