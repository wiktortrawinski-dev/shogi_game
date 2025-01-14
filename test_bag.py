from piece import (
Pawn, Lance, Knight, SilverGeneral, GoldGeneral, Rook, Bishop,
PromotedPawn, PromotedLance, PromotedKnight,
PromotedSilver, PromotedRook, PromotedBishop
)
from player import Player, Direction
from bag import GameBag


def test_bag_add_piece():
    player = Player('player', Direction.UP)
    bag = GameBag(player)
    pawn = Pawn(3, 4, player)
    lance = Lance(3, 4, player)
    knight = Knight(3, 4, player)
    silver = SilverGeneral(3, 4, player)
    gold = GoldGeneral(3, 4, player)
    rook = Rook(3, 4, player)
    bishop = Bishop(3, 4, player)
    bag.add_piece(pawn)
    assert bag.content[6][1] == 1
    bag.add_piece(lance)
    assert bag.content[0][1] == 1
    bag.add_piece(knight)
    assert bag.content[1][1] == 1
    bag.add_piece(silver)
    assert bag.content[2][1] == 1
    bag.add_piece(gold)
    assert bag.content[3][1] == 1
    bag.add_piece(rook)
    assert bag.content[5][1] == 1
    bag.add_piece(bishop)
    assert bag.content[4][1] == 1


def test_bag_add_promoted_piece():
    player = Player('player', Direction.UP)
    bag = GameBag(player)
    p_pawn = PromotedPawn(3, 4, player)
    p_lance = PromotedLance(3, 4, player)
    p_knight = PromotedKnight(3, 4, player)
    p_silver = PromotedSilver(3, 4, player)
    p_rook = PromotedRook(3, 4, player)
    p_bishop = PromotedBishop(3, 4, player)
    bag.add_piece(p_pawn)
    assert bag.content[6][1] == 1
    bag.add_piece(p_lance)
    assert bag.content[0][1] == 1
    bag.add_piece(p_knight)
    assert bag.content[1][1] == 1
    bag.add_piece(p_silver)
    assert bag.content[2][1] == 1
    bag.add_piece(p_rook)
    assert bag.content[5][1] == 1
    bag.add_piece(p_bishop)
    assert bag.content[4][1] == 1


def test_bag_remove_piece():
    player = Player('player', Direction.UP)
    bag = GameBag(player)
    pawn = Pawn(3, 4, player)
    lance = Lance(3, 4, player)
    knight = Knight(3, 4, player)
    silver = SilverGeneral(3, 4, player)
    gold = GoldGeneral(3, 4, player)
    rook = Rook(3, 4, player)
    bishop = Bishop(3, 4, player)
    bag.add_piece(pawn)
    bag.add_piece(lance)
    bag.add_piece(knight)
    bag.add_piece(silver)
    bag.add_piece(gold)
    bag.add_piece(rook)
    bag.add_piece(bishop)
    bag.remove_piece(pawn)
    bag.remove_piece(lance)
    bag.remove_piece(knight)
    bag.remove_piece(silver)
    bag.remove_piece(gold)
    bag.remove_piece(rook)
    bag.remove_piece(bishop)
    assert bag.content[6][1] == 0
    assert bag.content[0][1] == 0
    assert bag.content[1][1] == 0
    assert bag.content[2][1] == 0
    assert bag.content[3][1] == 0
    assert bag.content[5][1] == 0
    assert bag.content[4][1] == 0
