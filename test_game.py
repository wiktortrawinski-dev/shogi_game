from game import Game
from player import Player, Direction
from piece import Lance, Knight, Pawn


def test_change_turn():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    assert game.currentPlayer == game.player1
    assert game.currentBag == game.bag1
    game.change_turn()
    assert game.currentPlayer == game.player2
    assert game.currentBag == game.bag2


def test_click_bag():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    game.bag1.content[0][1] += 1
    game.click_bag(2, 0)
    assert game.message == 'This is not your bag'
    game.click_bag(3, 10)
    assert game.message == "You don't have this piece in your bag"
    game.click_bag(2, 10)
    assert game.chosenPiece == Lance(2, 10, player1)


def test_click_borad():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    game.click_board(5, 7)
    assert game.chosenPiece == game.board.select_piece(5, 7)
    game.click_board(6, 7)
    assert game.chosenPiece == game.board.select_piece(6, 7)
    game.click_board(6, 6)
    assert game.chosenPiece is None


def test_drop_from_bag_lance():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    game.chosenPiece = Lance(2, 10, player1)
    game.drop_from_bag(2, 2)
    assert game.message == "You can't capture straight from the bag"
    game.drop_from_bag(2, 8)
    assert game.chosenPiece == game.board.select_piece(2, 8)
    game.chosenPiece = Lance(2, 10, player1)
    game.board.pieces[0][0] = None
    game.drop_from_bag(1, 1)
    assert game.message == "Lance can't be droped here"
    game.drop_from_bag(5, 5)
    assert game.chosenPiece is None
    assert game.currentPlayer == player2
    game.chosenPiece = Lance(2, 0, player2)
    game.board.pieces[8][0] = None
    game.drop_from_bag(1, 9)
    assert game.message == "Lance can't be droped here"
    game.drop_from_bag(1, 8)
    assert game.chosenPiece is None
    assert game.currentPlayer == player1


def test_drop_from_bag_knight():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    game.chosenPiece = Knight(3, 10, player1)
    game.board.pieces[0][0] = None
    game.drop_from_bag(1, 1)
    assert game.message == "Knight can't be droped here"
    game.drop_from_bag(1, 2)
    assert game.message == "Knight can't be droped here"
    game.drop_from_bag(2, 4)
    assert game.chosenPiece is None
    assert game.currentPlayer == player2
    game.chosenPiece = Knight(3, 0, player2)
    game.board.pieces[8][0] = None
    game.drop_from_bag(1, 9)
    assert game.message == "Knight can't be droped here"
    game.drop_from_bag(1, 8)
    assert game.message == "Knight can't be droped here"
    game.drop_from_bag(1, 6)
    assert game.chosenPiece is None
    assert game.currentPlayer == player1


def test_drop_from_bag_pawn():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    game.chosenPiece = Pawn(8, 10, player1)
    game.board.pieces[0][0] = None
    game.drop_from_bag(1, 1)
    assert game.message == "Pawn can't be droped here"
    game.change_turn()
    game.chosenPiece = Pawn(8, 0, player2)
    game.board.pieces[8][0] = None
    game.drop_from_bag(1, 9)
    assert game.message == "Pawn can't be droped here"
    game.change_turn()
    game.drop_from_bag(1, 6)
    assert game.message == "There is your unpromoted pawn in this column"
    game.change_turn()
    game.chosenPiece = Pawn(8, 0, player2)
    game.drop_from_bag(1, 4)
    assert game.message == "There is your unpromoted pawn in this column"


def test_make_move():
    player1 = Player('player1', Direction.UP)
    player2 = Player('player2', Direction.DOWN)
    game = Game(player1, player2)
    game.chosenPiece = Pawn(6, 4, player1)
    game.make_move(6, 3)
    assert game.message == "player1 to promote your Pawn press button 'P'"
    assert game.chosenPiece is None
    game.chosenPiece = Lance(5, 8, player2)
    game.make_move(5, 9)
    assert game.message == 'player2 won!'
