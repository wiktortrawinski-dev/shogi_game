from piece import (Piece, Pawn, Knight, Lance, SilverGeneral,
Rook, Bishop, GoldGeneral, King)
from player import Player, Direction


class Gameboard:
    """
    Represents the game board for a Shogi game.

    Attributes:
        p1 (Player): Player 1.
        p2 (Player): Player 2.
        piece_to_be_promoted (Piece): Piece that is eligible for promotion.
        pieces (list): A 2D list representing the game board,
                      where each element is a Piece object or None.
    """
    def __init__(self, player1: Player, player2: Player):
        """
        Initializes a new Gameboard object.

        Args:
            player1 (Player): Player 1.
            player2 (Player): Player 2.
        """
        self.p1 = player1
        self.p2 = player2
        self.piece_to_be_promoted = None
        self.pieces = [
        [Lance(1, 1, self.p2), Knight(2, 1, self.p2), SilverGeneral(3, 1, self.p2),
         GoldGeneral(4, 1, self.p2), King(5, 1, self.p2), GoldGeneral(6, 1, self.p2),
         SilverGeneral(7, 1, self.p2), Knight(8, 1, self.p2), Lance(9, 1, self.p2)],

        [None, Rook(2, 2, self.p2), None, None, None,
         None, None, Bishop(8, 2, self.p2), None],

        [Pawn(1, 3, self.p2), Pawn(2, 3, self.p2), Pawn(3, 3, self.p2),
         Pawn(4, 3, self.p2), Pawn(5, 3, self.p2), Pawn(6, 3, self.p2),
         Pawn(7, 3, self.p2), Pawn(8, 3, self.p2), Pawn(9, 3, self.p2)],

        [None, None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None, None],

        [Pawn(1, 7, self.p1), Pawn(2, 7, self.p1), Pawn(3, 7, self.p1),
         Pawn(4, 7, self.p1), Pawn(5, 7, self.p1), Pawn(6, 7, self.p1),
         Pawn(7, 7, self.p1), Pawn(8, 7, self.p1), Pawn(9, 7, self.p1)],

        [None, Bishop(2, 8, self.p1), None, None, None,
         None, None, Rook(8, 8, self.p1), None],

        [Lance(1, 9, self.p1), Knight(2, 9, self.p1), SilverGeneral(3, 9, self.p1),
         GoldGeneral(4, 9, self.p1), King(5, 9, self.p1), GoldGeneral(6, 9, self.p1),
         SilverGeneral(7, 9, self.p1), Knight(8, 9, self.p1), Lance(9, 9, self.p1)]]

    def select_piece(self, col, row):
        """
        Selects the piece at the given coordinates.

        Args:
            col (int): Column of the piece.
            row (int): Row of the piece.

        Returns:
            Piece: The piece at the given coordinates, or None if no piece is present.
        """
        return self.pieces[row - 1][col - 1]

    def is_occupied_by_opponent(self, piece: Piece, field: tuple[:int, int]):
        """
        Checks if the given field is occupied by an opponent's piece.

        Args:
            piece (Piece): The piece making the move.
            field (tuple): The target field (col, row).

        Returns:
            bool: True if the field is occupied by an opponent's piece, False otherwise.
        """
        if self.select_piece(field[0], field[1]) is None:
            return False
        return self.select_piece(field[0], field[1]).owner != piece.owner

    def is_free(self, field: tuple[int, int]):
        """
        Checks if the given field is empty.

        Args:
            field (tuple): The target field (col, row).

        Returns:
            bool: True if the field is empty, False otherwise.
        """
        return str(self.select_piece(field[0], field[1])) == 'None'

    def is_path_free(self, piece, field):
        """
        Checks if the path between the piece's current position
        and the target field is clear.

        Args:
            piece (Piece): The piece making the move.
            field (tuple): The target field (col, row).

        Returns:
            bool: True if the path is clear, False otherwise.
        """
        straight = ['Lance', 'Rook', 'Promoted Rook']  # figures that move straight
        diagonal = ['Bishop', 'Promoted Bishop']  # figures that move diagonal
        if str(piece) in straight:
            if piece.col == field[0]:
                for i in range(min(piece.row, field[1]) + 1, max(piece.row, field[1])):
                    if self.select_piece(piece.col, i) is not None:
                        return False
            if piece.row == field[1]:
                for i in range(min(piece.col, field[0]) + 1, max(piece.col, field[0])):
                    if self.select_piece(i, piece.row) is not None:
                        return False
        elif str(piece) in diagonal:
            if piece.col < field[0] and piece.row < field[1]:
                for i in range(1, field[0] - piece.col):
                    if self.select_piece(piece.col + i, piece.row + i) is not None:
                        return False
            if piece.col < field[0] and piece.row > field[1]:
                for i in range(1, field[0] - piece.col):
                    if self.select_piece(piece.col + i, piece.row - i) is not None:
                        return False
            if piece.col > field[0] and piece.row < field[1]:
                for i in range(1, piece.col - field[0]):
                    if self.select_piece(piece.col - i, piece.row + i) is not None:
                        return False
            if piece.col > field[0] and piece.row > field[1]:
                for i in range(1, piece.col - field[0]):
                    if self.select_piece(piece.col - i, piece.row - i) is not None:
                        return False
        return True

    def is_promotion_possible(self, old_row: int, piece: Piece):
        """
        Checks if the piece can be promoted.

        Args:
            old_row (int): The piece's original row.
            piece (Piece): The piece being moved.

        Returns:
            bool: True if the piece can be promoted, False otherwise.
        """
        if piece.is_promotion_possible():
            if ((piece.owner.direction == Direction.UP
                 and (piece.row in [1, 2, 3] or old_row in [1, 2, 3]))
                 or (piece.owner.direction == Direction.DOWN
                 and (piece.row in [7, 8, 9] or old_row in [7, 8, 9]))):
                return True
        return False

    def is_promotion_obligatory(self, piece: Piece):
        """
        Checks if the piece must be promoted.

        Args:
            piece (Piece): The piece being moved.

        Returns:
            bool: True if the piece must be promoted, False otherwise.
        """
        if piece.is_promotion_possible():
            if (type(piece) is Knight):
                return piece.row in [1, 2, 8, 9]
            if (type(piece) is Lance or type(piece) is Pawn):
                return piece.row in [1, 9]
        return False

    def change_on_board(self, piece, field):
        """
        Moves the piece to the specified field on the board.

        Args:
            piece (Piece): The piece to move.
            field (tuple): The target field (col, row).
        """
        old_row = piece.row
        self.pieces[piece.row - 1][piece.col - 1] = None
        piece.col, piece.row = field[0], field[1]
        self.pieces[field[1] - 1][field[0] - 1] = piece
        # check promotion
        if self.is_promotion_possible(old_row, piece):
            if self.is_promotion_obligatory(piece):
                self.promote_piece(piece)
            else:
                self.piece_to_be_promoted = piece

    def move_piece(self, piece, field: tuple[int, int]):
        """
        Moves the piece to the specified field if the move is valid.

        Args:
            piece (Piece): The piece to move.
            field (tuple): The target field (col, row).

        Returns:
            str: An error message if the move is invalid, otherwise an empty string.
        """
        if piece.check_move(field[0], field[1]):
            if self.is_path_free(piece, field):
                if self.is_free(field) or self.is_occupied_by_opponent(piece, field):
                    self.change_on_board(piece, field)
                else:
                    return 'This field is occupied by your piece'
            else:
                return 'Path is blocked'
        else:
            return f"{str(piece)} can't make this move"
        return ''

    def promote_piece(self, piece):
        """
        Promotes the given piece on the board.

        Args:
            piece (Piece): The piece to promote.
        """
        self.pieces[piece.row - 1][piece.col - 1] = piece.promote()

    def downgrade_piece(self, piece):
        """
        Downgrades the given piece on the board if it is promoted.

        Args:
            piece (Piece): The piece to downgrade.
        """
        if piece.is_promoted():
            self.pieces[piece.row - 1][piece.col - 1] = piece.downgrade()

    def pawn_is_in_column(self, col, player):
        """
        Checks if a pawn belonging to the given player is in the given column.

        Args:
            col (int): The column to check.
            player (Player): The player to check for.

        Returns:
            bool: True if a pawn belonging to the player is in the column,
                  False otherwise.
        """
        for row in range(9):
            piece = self.pieces[row][col - 1]
            if str(piece) == 'Pawn' and piece.owner == player:
                return True
        return False
