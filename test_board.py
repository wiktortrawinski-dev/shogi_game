from piece import (Pawn, Knight, Lance, SilverGeneral,
Rook, Bishop, GoldGeneral, King, PromotedPawn)
from player import Player, Direction
from board import Gameboard


def test_select_piece():
    p1 = Player('player1', Direction.UP)
    p2 = Player('player2', Direction.DOWN)
    board = Gameboard(p1, p2)
    assert board.select_piece(1, 1) == Lance(1, 1, p2)
    assert board.select_piece(2, 1) == Knight(2, 1, p2)
    assert board.select_piece(3, 1) == SilverGeneral(3, 1, p2)
    assert board.select_piece(4, 1) == GoldGeneral(4, 1, p2)
    assert board.select_piece(5, 1) == King(5, 1, p2)
    assert board.select_piece(6, 1) == GoldGeneral(6, 1, p2)
    assert board.select_piece(7, 1) == SilverGeneral(7, 1, p2)
    assert board.select_piece(8, 1) == Knight(8, 1, p2)
    assert board.select_piece(2, 2) == Rook(2, 2, p2)
    assert board.select_piece(8, 2) == Bishop(8, 2, p2)
    assert board.select_piece(1, 3) == Pawn(1, 3, p2)
    assert board.select_piece(5, 5) is None
    assert board.select_piece(5, 9) == King(5, 9, p1)


def test_is_occupied_by_opponent():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = board.select_piece(9, 9)
    p2 = board.select_piece(1, 1)
    assert board.is_occupied_by_opponent(p1, (1, 1)) is True
    assert board.is_occupied_by_opponent(p1, (5, 5)) is False
    assert board.is_occupied_by_opponent(p1, (8, 9)) is False
    assert board.is_occupied_by_opponent(p2, (9, 9)) is True
    assert board.is_occupied_by_opponent(p2, (9, 1)) is False
    assert board.is_occupied_by_opponent(p2, (5, 5)) is False


def test_is_free():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    assert board.is_free((1, 1)) is False
    assert board.is_free((5, 5)) is True
    assert board.is_free((8, 9)) is False
    assert board.is_free((9, 9)) is False
    assert board.is_free((9, 1)) is False
    assert board.is_free((1, 6)) is True


def test_is_path_free_straight():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    rook1 = Rook(5, 5, player1)
    rook2 = board.select_piece(2, 2)
    assert board.is_path_free(rook1, (5, 6)) is True
    assert board.is_path_free(rook1, (5, 7)) is True
    assert board.is_path_free(rook1, (5, 8)) is False
    assert board.is_path_free(rook1, (5, 9)) is False
    assert board.is_path_free(rook1, (5, 4)) is True
    assert board.is_path_free(rook1, (5, 3)) is True
    assert board.is_path_free(rook1, (5, 2)) is False
    assert board.is_path_free(rook1, (5, 1)) is False
    assert board.is_path_free(rook2, (1, 2)) is True
    assert board.is_path_free(rook2, (3, 2)) is True
    assert board.is_path_free(rook2, (4, 2)) is True
    assert board.is_path_free(rook2, (5, 2)) is True
    assert board.is_path_free(rook2, (6, 2)) is True
    assert board.is_path_free(rook2, (7, 2)) is True
    assert board.is_path_free(rook2, (8, 2)) is True
    assert board.is_path_free(rook2, (9, 2)) is False


def test_is_path_free_diagonal():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    bishop1 = Bishop(5, 5, player1)
    assert board.is_path_free(bishop1, (6, 4)) is True
    assert board.is_path_free(bishop1, (7, 3)) is True
    assert board.is_path_free(bishop1, (8, 2)) is False
    assert board.is_path_free(bishop1, (9, 1)) is False
    assert board.is_path_free(bishop1, (4, 4)) is True
    assert board.is_path_free(bishop1, (3, 3)) is True
    assert board.is_path_free(bishop1, (2, 2)) is False
    assert board.is_path_free(bishop1, (1, 1)) is False
    assert board.is_path_free(bishop1, (6, 6)) is True
    assert board.is_path_free(bishop1, (7, 7)) is True
    assert board.is_path_free(bishop1, (8, 8)) is False
    assert board.is_path_free(bishop1, (9, 9)) is False
    assert board.is_path_free(bishop1, (4, 6)) is True
    assert board.is_path_free(bishop1, (3, 7)) is True
    assert board.is_path_free(bishop1, (2, 8)) is False
    assert board.is_path_free(bishop1, (1, 9)) is False


def test_is_promotion_possible_entering():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p53 = Pawn(5, 3, player1)
    p52 = Pawn(5, 2, player1)
    p51 = Pawn(5, 1, player1)
    p57 = Pawn(5, 7, player2)
    p58 = Pawn(5, 8, player2)
    p59 = Pawn(5, 9, player2)
    p_53 = Pawn(5, 3, player2)
    p_52 = Pawn(5, 2, player2)
    p_51 = Pawn(5, 1, player2)
    p_57 = Pawn(5, 7, player1)
    p_58 = Pawn(5, 8, player1)
    p_59 = Pawn(5, 9, player1)
    assert board.is_promotion_possible(5, p53) is True
    assert board.is_promotion_possible(5, p52) is True
    assert board.is_promotion_possible(5, p51) is True
    assert board.is_promotion_possible(5, p57) is True
    assert board.is_promotion_possible(5, p58) is True
    assert board.is_promotion_possible(5, p59) is True
    assert board.is_promotion_possible(5, p_53) is False
    assert board.is_promotion_possible(5, p_52) is False
    assert board.is_promotion_possible(5, p_51) is False
    assert board.is_promotion_possible(5, p_57) is False
    assert board.is_promotion_possible(5, p_58) is False
    assert board.is_promotion_possible(5, p_59) is False


def test_is_promotion_possible_leaving():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p53 = Pawn(5, 5, player1)
    p52 = Pawn(5, 5, player1)
    p51 = Pawn(5, 5, player1)
    p57 = Pawn(5, 5, player2)
    p58 = Pawn(5, 5, player2)
    p59 = Pawn(5, 5, player2)
    p_53 = Pawn(5, 5, player2)
    p_52 = Pawn(5, 5, player2)
    p_51 = Pawn(5, 5, player2)
    p_57 = Pawn(5, 5, player1)
    p_58 = Pawn(5, 5, player1)
    p_59 = Pawn(5, 5, player1)
    assert board.is_promotion_possible(1, p53) is True
    assert board.is_promotion_possible(2, p52) is True
    assert board.is_promotion_possible(3, p51) is True
    assert board.is_promotion_possible(7, p57) is True
    assert board.is_promotion_possible(8, p58) is True
    assert board.is_promotion_possible(9, p59) is True
    assert board.is_promotion_possible(1, p_53) is False
    assert board.is_promotion_possible(2, p_52) is False
    assert board.is_promotion_possible(3, p_51) is False
    assert board.is_promotion_possible(7, p_57) is False
    assert board.is_promotion_possible(8, p_58) is False
    assert board.is_promotion_possible(9, p_59) is False


def test_is_promotion_obligatory_knight():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    knight1 = Knight(5, 1, player1)
    knight2 = Knight(5, 2, player1)
    knight3 = Knight(5, 3, player1)
    knight7 = Knight(5, 7, player2)
    knight8 = Knight(5, 8, player2)
    knight9 = Knight(5, 9, player2)
    assert board.is_promotion_obligatory(knight1) is True
    assert board.is_promotion_obligatory(knight2) is True
    assert board.is_promotion_obligatory(knight3) is False
    assert board.is_promotion_obligatory(knight7) is False
    assert board.is_promotion_obligatory(knight8) is True
    assert board.is_promotion_obligatory(knight9) is True


def test_is_promotion_obligatory_pawn_or_lance():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    lance1 = Lance(5, 1, player1)
    lance2 = Lance(5, 2, player1)
    lance3 = Lance(5, 3, player1)
    pawn1 = Pawn(5, 1, player1)
    pawn2 = Pawn(5, 2, player1)
    pawn3 = Pawn(5, 3, player1)
    lance7 = Lance(5, 7, player2)
    lance8 = Lance(5, 8, player2)
    lance9 = Lance(5, 9, player2)
    pawn7 = Pawn(5, 7, player1)
    pawn8 = Pawn(5, 8, player1)
    pawn9 = Pawn(5, 9, player1)
    assert board.is_promotion_obligatory(lance1) is True
    assert board.is_promotion_obligatory(lance2) is False
    assert board.is_promotion_obligatory(lance3) is False
    assert board.is_promotion_obligatory(pawn1) is True
    assert board.is_promotion_obligatory(pawn2) is False
    assert board.is_promotion_obligatory(pawn3) is False
    assert board.is_promotion_obligatory(lance7) is False
    assert board.is_promotion_obligatory(lance8) is False
    assert board.is_promotion_obligatory(lance9) is True
    assert board.is_promotion_obligatory(pawn7) is False
    assert board.is_promotion_obligatory(pawn8) is False
    assert board.is_promotion_obligatory(pawn9) is True


def test_change_on_board_no_promotion():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = board.select_piece(5, 7)
    assert board.select_piece(5, 7) == p1
    board.change_on_board(p1, (5, 6))
    assert board.select_piece(5, 7) is None
    assert board.select_piece(5, 6) == p1


def test_change_on_board_promotion():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = board.select_piece(5, 7)
    assert board.select_piece(5, 7) == p1
    board.change_on_board(p1, (5, 3))
    assert board.select_piece(5, 7) is None
    assert board.select_piece(5, 3) == p1
    assert board.piece_to_be_promoted == p1


def test_change_on_board_obligatory_promotion():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = board.select_piece(5, 7)
    assert board.select_piece(5, 7) == p1
    board.change_on_board(p1, (5, 1))
    assert board.select_piece(5, 7) is None
    assert board.select_piece(5, 1) == p1.promote()
    assert board.piece_to_be_promoted is None


def test_move_piece():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = board.select_piece(5, 7)
    r1 = board.select_piece(8, 8)
    assert board.move_piece(p1, (5, 6)) == ''
    assert board.move_piece(r1, (8, 6)) == 'Path is blocked'
    assert board.move_piece(r1, (8, 7)) == 'This field is occupied by your piece'
    assert board.move_piece(r1, (4, 6)) == "Rook can't make this move"


def test_promote_piece():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = board.select_piece(5, 7)
    assert board.select_piece(5, 7) == p1
    board.promote_piece(p1)
    assert board.select_piece(5, 7) == p1.promote()


def test_downgrade_piece():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    p1 = PromotedPawn(5, 5, player1)
    board.downgrade_piece(p1)
    assert board.select_piece(5, 5) == p1.downgrade()


def test_pawn_is_in_column():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    board = Gameboard(player1, player2)
    board.pieces[6][4] = None
    board.pieces[2][2] = None
    assert board.pawn_is_in_column(1, player1) is True
    assert board.pawn_is_in_column(2, player1) is True
    assert board.pawn_is_in_column(3, player1) is True
    assert board.pawn_is_in_column(4, player1) is True
    assert board.pawn_is_in_column(5, player1) is False
    assert board.pawn_is_in_column(6, player1) is True
    assert board.pawn_is_in_column(7, player1) is True
    assert board.pawn_is_in_column(8, player1) is True
    assert board.pawn_is_in_column(9, player1) is True
    assert board.pawn_is_in_column(1, player2) is True
    assert board.pawn_is_in_column(2, player2) is True
    assert board.pawn_is_in_column(3, player2) is False
    assert board.pawn_is_in_column(4, player2) is True
    assert board.pawn_is_in_column(5, player2) is True
    assert board.pawn_is_in_column(6, player2) is True
    assert board.pawn_is_in_column(7, player2) is True
    assert board.pawn_is_in_column(8, player2) is True
    assert board.pawn_is_in_column(9, player2) is True
