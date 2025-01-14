import sys


def main():
    """
    Main function for the Shogi game.

    Parses command-line arguments, checks for invalid input,
    creates a Game object, and starts the game.
    """
    if len(sys.argv) < 3:
        print("Input names of two players as parameters")
    else:
        if sys.argv[1] == sys.argv[2]:
            print("Use two uniqe names")
        else:
            from game import Game
            player1_name = sys.argv[1] if not None else "Player_1"
            player2_name = sys.argv[2] if not None else "Player_2"
            shogi = Game(player1_name, player2_name)
            shogi.start_game()


if __name__ == '__main__':
    main()
