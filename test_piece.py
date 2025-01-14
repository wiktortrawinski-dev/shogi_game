from piece import (
Pawn, Lance, Knight, SilverGeneral, GoldGeneral, King, Rook, Bishop,
PromotedPawn, PromotedLance, PromotedKnight,
PromotedSilver, PromotedRook, PromotedBishop
)
from player import Player, Direction


def test_pawn_check_move():
    player1 = Player('player', Direction.UP)
    p1 = Pawn(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = Pawn(3, 4, player2)
    assert p1.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True


def test_lance_check_move():
    player1 = Player('player', Direction.UP)
    p1 = Lance(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = Lance(3, 4, player2)
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 2) is True
    assert p1.check_move(3, 1) is True
    assert p1.check_move(3, 0) is False
    assert p2.check_move(3, 5) is True
    assert p2.check_move(3, 6) is True
    assert p2.check_move(3, 7) is True
    assert p2.check_move(3, 8) is True
    assert p2.check_move(3, 9) is True
    assert p2.check_move(3, 10) is False


def test_knight_check_move():
    player1 = Player('player', Direction.UP)
    p1 = Knight(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = Knight(3, 4, player2)
    assert p1.check_move(2, 2) is True
    assert p1.check_move(4, 2) is True
    assert p2.check_move(2, 6) is True
    assert p2.check_move(4, 6) is True


def test_silver_general_check_move():
    player1 = Player('player', Direction.UP)
    p1 = SilverGeneral(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = SilverGeneral(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is False
    assert p1.check_move(2, 5) is True
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is False
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is False
    assert p1.check_move(4, 5) is True
    assert p2.check_move(2, 3) is True
    assert p2.check_move(2, 4) is False
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is False
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is True
    assert p2.check_move(4, 4) is False
    assert p2.check_move(4, 5) is True


def test_gold_general_check_move():
    player1 = Player('player', Direction.UP)
    p1 = GoldGeneral(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = GoldGeneral(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(2, 5) is False
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(4, 5) is False
    assert p2.check_move(2, 3) is False
    assert p2.check_move(2, 4) is True
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is False
    assert p2.check_move(4, 4) is True
    assert p2.check_move(4, 5) is True


def test_king_check_move():
    player1 = Player('player', Direction.UP)
    p1 = King(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = King(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(2, 5) is True
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(4, 5) is True
    assert p2.check_move(2, 3) is True
    assert p2.check_move(2, 4) is True
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is True
    assert p2.check_move(4, 4) is True
    assert p2.check_move(4, 5) is True


def test_rook_check_move():
    player1 = Player('player', Direction.UP)
    p1 = Rook(3, 4, player1)
    assert p1.check_move(3, 1) is True
    assert p1.check_move(3, 2) is True
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 4) is False
    assert p1.check_move(3, 5) is True
    assert p1.check_move(3, 6) is True
    assert p1.check_move(3, 7) is True
    assert p1.check_move(3, 8) is True
    assert p1.check_move(3, 9) is True
    assert p1.check_move(1, 4) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(5, 4) is True
    assert p1.check_move(6, 4) is True
    assert p1.check_move(7, 4) is True
    assert p1.check_move(8, 4) is True
    assert p1.check_move(9, 4) is True


def test_bishop_check_move():
    player1 = Player('player', Direction.UP)
    p1 = Bishop(3, 4, player1)
    assert p1.check_move(1, 2) is True
    assert p1.check_move(2, 3) is True
    assert p1.check_move(3, 4) is False
    assert p1.check_move(4, 5) is True
    assert p1.check_move(5, 6) is True
    assert p1.check_move(6, 7) is True
    assert p1.check_move(7, 8) is True
    assert p1.check_move(8, 9) is True
    assert p1.check_move(9, 10) is False
    assert p1.check_move(1, 6) is True
    assert p1.check_move(2, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(5, 2) is True
    assert p1.check_move(6, 1) is True
    assert p1.check_move(7, 0) is False


def test_promoted_pawn_check_move():
    player1 = Player('player', Direction.UP)
    p1 = PromotedPawn(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = PromotedPawn(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(2, 5) is False
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(4, 5) is False
    assert p2.check_move(2, 3) is False
    assert p2.check_move(2, 4) is True
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is False
    assert p2.check_move(4, 4) is True
    assert p2.check_move(4, 5) is True


def test_promoted_lance_check_move():
    player1 = Player('player', Direction.UP)
    p1 = PromotedLance(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = PromotedLance(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(2, 5) is False
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(4, 5) is False
    assert p2.check_move(2, 3) is False
    assert p2.check_move(2, 4) is True
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is False
    assert p2.check_move(4, 4) is True
    assert p2.check_move(4, 5) is True


def test_promoted_knight_check_move():
    player1 = Player('player', Direction.UP)
    p1 = PromotedKnight(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = PromotedKnight(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(2, 5) is False
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(4, 5) is False
    assert p2.check_move(2, 3) is False
    assert p2.check_move(2, 4) is True
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is False
    assert p2.check_move(4, 4) is True
    assert p2.check_move(4, 5) is True


def test_promoted_silver_check_move():
    player1 = Player('player', Direction.UP)
    p1 = PromotedSilver(3, 4, player1)
    player2 = Player('player', Direction.DOWN)
    p2 = PromotedSilver(3, 4, player2)
    assert p1.check_move(2, 3) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(2, 5) is False
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(4, 5) is False
    assert p2.check_move(2, 3) is False
    assert p2.check_move(2, 4) is True
    assert p2.check_move(2, 5) is True
    assert p2.check_move(3, 3) is True
    assert p2.check_move(3, 5) is True
    assert p2.check_move(4, 3) is False
    assert p2.check_move(4, 4) is True
    assert p2.check_move(4, 5) is True


def test_promoted_rook_check_move():
    player1 = Player('player', Direction.UP)
    p1 = PromotedRook(3, 4, player1)
    assert p1.check_move(3, 1) is True
    assert p1.check_move(3, 2) is True
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 4) is False
    assert p1.check_move(3, 5) is True
    assert p1.check_move(3, 6) is True
    assert p1.check_move(3, 7) is True
    assert p1.check_move(3, 8) is True
    assert p1.check_move(3, 9) is True
    assert p1.check_move(1, 4) is True
    assert p1.check_move(2, 4) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(5, 4) is True
    assert p1.check_move(6, 4) is True
    assert p1.check_move(7, 4) is True
    assert p1.check_move(8, 4) is True
    assert p1.check_move(9, 4) is True
    assert p1.check_move(2, 3) is True
    assert p1.check_move(4, 5) is True
    assert p1.check_move(2, 5) is True
    assert p1.check_move(4, 3) is True


def test_promoted_bishop_check_move():
    player1 = Player('player', Direction.UP)
    p1 = PromotedBishop(3, 4, player1)
    assert p1.check_move(1, 2) is True
    assert p1.check_move(2, 3) is True
    assert p1.check_move(3, 4) is False
    assert p1.check_move(4, 5) is True
    assert p1.check_move(5, 6) is True
    assert p1.check_move(6, 7) is True
    assert p1.check_move(7, 8) is True
    assert p1.check_move(8, 9) is True
    assert p1.check_move(9, 10) is False
    assert p1.check_move(1, 6) is True
    assert p1.check_move(2, 5) is True
    assert p1.check_move(4, 3) is True
    assert p1.check_move(5, 2) is True
    assert p1.check_move(6, 1) is True
    assert p1.check_move(7, 0) is False
    assert p1.check_move(2, 4) is True
    assert p1.check_move(4, 4) is True
    assert p1.check_move(3, 3) is True
    assert p1.check_move(3, 5) is True


def test_is_promotion_possible():
    player1 = Player('player', Direction.UP)
    pawn = Pawn(3, 4, player1)
    lance = Lance(3, 4, player1)
    knight = Knight(3, 4, player1)
    silver = SilverGeneral(3, 4, player1)
    gold = GoldGeneral(3, 4, player1)
    king = King(3, 4, player1)
    rook = Rook(3, 4, player1)
    bishop = Bishop(3, 4, player1)
    p_pawn = PromotedPawn(3, 4, player1)
    p_lance = PromotedLance(3, 4, player1)
    p_knight = PromotedKnight(3, 4, player1)
    p_silver = PromotedSilver(3, 4, player1)
    p_rook = PromotedRook(3, 4, player1)
    p_bishop = PromotedBishop(3, 4, player1)
    assert pawn.is_promotion_possible() is True
    assert lance.is_promotion_possible() is True
    assert knight.is_promotion_possible() is True
    assert silver.is_promotion_possible() is True
    assert gold.is_promotion_possible() is False
    assert king.is_promotion_possible() is False
    assert rook.is_promotion_possible() is True
    assert bishop.is_promotion_possible() is True
    assert p_pawn.is_promotion_possible() is False
    assert p_lance.is_promotion_possible() is False
    assert p_knight.is_promotion_possible() is False
    assert p_silver.is_promotion_possible() is False
    assert p_rook.is_promotion_possible() is False
    assert p_bishop.is_promotion_possible() is False


def test_is_promoted():
    player1 = Player('player', Direction.UP)
    pawn = Pawn(3, 4, player1)
    lance = Lance(3, 4, player1)
    knight = Knight(3, 4, player1)
    silver = SilverGeneral(3, 4, player1)
    gold = GoldGeneral(3, 4, player1)
    king = King(3, 4, player1)
    rook = Rook(3, 4, player1)
    bishop = Bishop(3, 4, player1)
    p_pawn = PromotedPawn(3, 4, player1)
    p_lance = PromotedLance(3, 4, player1)
    p_knight = PromotedKnight(3, 4, player1)
    p_silver = PromotedSilver(3, 4, player1)
    p_rook = PromotedRook(3, 4, player1)
    p_bishop = PromotedBishop(3, 4, player1)
    assert pawn.is_promoted() is False
    assert lance.is_promoted() is False
    assert knight.is_promoted() is False
    assert silver.is_promoted() is False
    assert gold.is_promoted() is False
    assert king.is_promoted() is False
    assert rook.is_promoted() is False
    assert bishop.is_promoted() is False
    assert p_pawn.is_promoted() is True
    assert p_lance.is_promoted() is True
    assert p_knight.is_promoted() is True
    assert p_silver.is_promoted() is True
    assert p_rook.is_promoted() is True
    assert p_bishop.is_promoted() is True


def test_promote():
    player1 = Player('player', Direction.UP)
    pawn = Pawn(3, 4, player1)
    lance = Lance(3, 4, player1)
    knight = Knight(3, 4, player1)
    silver = SilverGeneral(3, 4, player1)
    rook = Rook(3, 4, player1)
    bishop = Bishop(3, 4, player1)
    p_pawn = PromotedPawn(3, 4, player1)
    p_lance = PromotedLance(3, 4, player1)
    p_knight = PromotedKnight(3, 4, player1)
    p_silver = PromotedSilver(3, 4, player1)
    p_rook = PromotedRook(3, 4, player1)
    p_bishop = PromotedBishop(3, 4, player1)
    assert pawn.promote() == p_pawn
    assert lance.promote() == p_lance
    assert knight.promote() == p_knight
    assert silver.promote() == p_silver
    assert rook.promote() == p_rook
    assert bishop.promote() == p_bishop


def test_downgrade():
    player1 = Player('player', Direction.UP)
    pawn = Pawn(3, 4, player1)
    lance = Lance(3, 4, player1)
    knight = Knight(3, 4, player1)
    silver = SilverGeneral(3, 4, player1)
    rook = Rook(3, 4, player1)
    bishop = Bishop(3, 4, player1)
    p_pawn = PromotedPawn(3, 4, player1)
    p_lance = PromotedLance(3, 4, player1)
    p_knight = PromotedKnight(3, 4, player1)
    p_silver = PromotedSilver(3, 4, player1)
    p_rook = PromotedRook(3, 4, player1)
    p_bishop = PromotedBishop(3, 4, player1)
    assert p_pawn.downgrade() == pawn
    assert p_lance.downgrade() == lance
    assert p_knight.downgrade() == knight
    assert p_silver.downgrade() == silver
    assert p_rook.downgrade() == rook
    assert p_bishop.downgrade() == bishop
