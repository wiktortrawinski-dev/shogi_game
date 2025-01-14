from board import Gameboard
from bag import GameBag
from player import Player, Direction
from constants import WHITE, BLACK, LIGHT_BEIGE, DARK_BEIGE, DARKER_BEIGE, RED
from constants import (WIDTH, HEIGHT, COLS, ROWS, SQUARE_SIZE,
                       BOARD_START_X, BOARD_START_Y)
from datetime import datetime
import copy
import pygame
import pygame.freetype

pygame.init()
my_font = pygame.freetype.SysFont('Arial', 20)


FPS = 60
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Shogi')
pygame.display.flip()


class Game:
    """
    Represents a game of Shogi.

    Attributes:
        _player1 (Player): Player 1.
        _player2 (Player): Player 2.
        currentPlayer (Player): The player whose turn it is currently.
        bag1 (GameBag): The bag of pieces for player 1.
        bag2 (GameBag): The bag of pieces for player 2.
        currentBag (GameBag): The bag of pieces for the current player.
        board (Gameboard): The game board.
        chosenPiece (Piece): The piece currently selected by the player,
                             or None if no piece is selected.
        message (str): A message to display to the player,
                       such as an error message or promotion prompt.
        number_of_moves (int): The number of moves that have been played in the game.
    """
    def __init__(self, player1_name: str, player2_name: str):
        """
        Initializes a new game of Shogi.

        Args:
            player1_name (str): The name of player 1.
            player2_name (str): The name of player 2.
        """
        self._player1 = Player(player1_name, Direction.UP)
        self._player2 = Player(player2_name, Direction.DOWN)
        self._init()

    @property
    def player1(self):
        """
        Returns player 1.
        """
        return self._player1

    @property
    def player2(self):
        """
        Returns player 2.
        """
        return self._player2

    def _init(self):
        """
        Initializes the game state.
        """
        self.currentPlayer = self.player1
        self.bag1 = GameBag(self.player1)
        self.bag2 = GameBag(self.player2)
        self.currentBag = self.bag1
        self.board = Gameboard(self.player1, self.player2)
        self.chosenPiece = None
        self.message = ''
        self.number_of_moves = 0

    def reset(self):
        '''
        Resets game to its ogriginal state.
        '''
        self._init()

    def update(self, win):
        """
        Updates the game display.

        Args:
            win (pygame.Surface): The game window surface.
        """
        self.draw_board(win)
        self.draw_bag(win, self.bag1)
        self.draw_bag(win, self.bag2)
        self.write_name(win, self.player1)
        self.write_name(win, self.player2)
        self.write_message(win)
        pygame.display.update()
        self.message = ''

    def draw_bag(self, win, bag):
        """
        Draws the contents of a bag on the game screen.

        Args:
            win (pygame.Surface): The game window surface.
            bag (GameBag): The bag to draw.
        """
        x = BOARD_START_X + SQUARE_SIZE
        if bag == self.bag1:
            y = BOARD_START_Y + SQUARE_SIZE * ROWS
        else:
            y = BOARD_START_Y - SQUARE_SIZE
        for index, item in enumerate(bag.content):
            size = SQUARE_SIZE
            item_position = (x + index * size, y)
            if (str(self.chosenPiece) == str(item[0])
                and item[0].owner == self.currentPlayer
                and self.chosenPiece.row in [0, 10]):
                pygame.draw.rect(win, LIGHT_BEIGE,
                                 (item_position[0], item_position[1], size, size))
                pygame.draw.rect(win, BLACK,
                                 (item_position[0], item_position[1], size, size), 2)
            image = pygame.image.load(item[0].image_path())
            if item[0].owner.direction == Direction.DOWN:
                image = pygame.transform.rotate(image, 180)
            win.blit(image,
            (item_position[0] + (SQUARE_SIZE - image.get_width()) / 2,
            item_position[1] + (SQUARE_SIZE - image.get_height()) / 2))
            color = WHITE if item[1] == 0 else RED
            my_font.render_to(win,
                (item_position[0] + SQUARE_SIZE - 15,
                 item_position[1] + SQUARE_SIZE - 15),
                str(item[1]), color)

    def draw_board(self, win):
        """
        Draws the game board on the screen.

        Args:
            win (pygame.Surface): The game window surface.
        """
        win.fill(BLACK)
        for row in range(ROWS):
            for col in range(COLS):
                square = (BOARD_START_X + col * SQUARE_SIZE,
                          BOARD_START_Y + row * SQUARE_SIZE,
                          SQUARE_SIZE, SQUARE_SIZE)
                if (self.chosenPiece is not None
                    and self.chosenPiece.row == row + 1
                    and self.chosenPiece.col == col + 1):
                    pygame.draw.rect(win, LIGHT_BEIGE, square)  # square below chosen piece
                else:
                    if row + 1 in [1, 2, 3, 7, 8, 9]:
                        pygame.draw.rect(win, DARKER_BEIGE, square)  # square below promoted area
                    else:
                        pygame.draw.rect(win, DARK_BEIGE, square)  # other squares
                pygame.draw.rect(win, BLACK, square, 2)  # border
                piece = self.board.pieces[row][col]
                # drawing pieces
                if piece is not None:
                    image = pygame.image.load(piece.image_path())
                    if piece.owner.direction == Direction.DOWN:
                        image = pygame.transform.rotate(image, 180)
                    win.blit(image,
                    (square[0] + (SQUARE_SIZE - image.get_width()) / 2,
                    square[1] + (SQUARE_SIZE - image.get_height()) / 2))

    def write_name(self, win, player):
        """
        Writes the player's name on the game screen.

        Args:
            win (pygame.Surface): The game window surface.
            player (Player): The player whose name to write.
        """
        color = RED if self.currentPlayer == player else WHITE
        text = my_font.render(player.name, color)[0]
        x = BOARD_START_X
        if player == self.player1:
            y = BOARD_START_Y + SQUARE_SIZE * (ROWS + 1)
        else:
            text_height = text.get_height()
            y = BOARD_START_Y - SQUARE_SIZE - text_height
        win.blit(text, (x, y))

    def write_message(self, win):
        """
        Writes a message on the game screen.

        Args:
            win (pygame.Surface): The game window surface.
        """
        text = my_font.render(self.message, RED)[0]
        text_width = text.get_width()
        win.blit(text, ((WIDTH - text_width) / 2, 10))

    def get_field_from_mouse(self, pos):
        """
        Converts mouse click coordinates to board row and column.

        Args:
            pos (tuple): The mouse click coordinates (x, y).

        Returns:
            tuple: A tuple containing the board row and column (col + 1, row + 1).
        """
        x, y = pos
        col = (x - BOARD_START_X) // SQUARE_SIZE
        row = (y - BOARD_START_Y) // SQUARE_SIZE
        return int(col) + 1, int(row) + 1

    def make_move(self, col, row):
        """
        Attempts to move a selected piece to the specified board position.

        Args:
            col: The column index of the destination position on the board (1-based).
            row: The row index of the destination position on the board (1-based).

        Returns:
            A string containing a message about the move's outcome if unsuccessful,
            otherwise an empty string.
        """
        clicked_piece = self.board.select_piece(col, row)
        self.message = self.board.move_piece(self.chosenPiece, (col, row))
        success = True if self.message == '' else False
        if (not success and clicked_piece is not None
            and clicked_piece.owner == self.currentPlayer):  # clicking own piece
            self.chosenPiece = clicked_piece
        elif success:  # made a proper move
            if (self.board.piece_to_be_promoted is not None):
                self.message = f"{self.currentPlayer} to promote your "
                self.message += f"{self.board.piece_to_be_promoted} press button 'P'"
            self.chosenPiece = None
            self.number_of_moves += 1
            if str(clicked_piece) == 'King':
                self.message = f"{self.currentPlayer} won!"
                self.save_to_file(self.currentPlayer)
                self.update_top_score_file(10)
                self.currentPlayer = None
            else:
                self.currentBag.add_piece(clicked_piece)
                self.change_turn()

    def drop_from_bag(self, col, row):
        """
        Attempts to place a piece from the current player's bag onto the board.

        Args:
            col: The column index of the destination position on the board (1-based).
            row: The row index of the destination position on the board (1-based).
        """
        clicked_piece = self.board.select_piece(col, row)
        if clicked_piece is None:
            if str(self.chosenPiece) == 'Lance':
                if ((self.currentPlayer == self.player1 and row == 1)
                    or (self.currentPlayer == self.player2 and row == 9)):
                    self.message = "Lance can't be droped here"
                    return
            elif str(self.chosenPiece) == 'Knight':
                if ((self.currentPlayer == self.player1 and row in [1, 2])
                    or (self.currentPlayer == self.player2 and row in [8, 9])):
                    self.message = "Knight can't be droped here"
                    return
            elif str(self.chosenPiece) == 'Pawn':
                if (((self.currentPlayer == self.player1 and row == 1)
                    or (self.currentPlayer == self.player2 and row == 9))):
                    self.message = "Pawn can't be droped here"
                    return
                elif self.board.pawn_is_in_column(col, self.currentPlayer):
                    self.message = "There is your unpromoted pawn in this column"
                    return
            self.chosenPiece.col, self.chosenPiece.row = col, row
            self.board.pieces[row - 1][col - 1] = self.chosenPiece
            self.currentBag.remove_piece(self.chosenPiece)
            self.chosenPiece = None
            self.change_turn()
        elif clicked_piece.owner == self.chosenPiece.owner:
            self.chosenPiece = clicked_piece
        else:
            self.message = "You can't capture straight from the bag"

    def click_board(self, col, row):
        """
        Handles a mouse click on the game board.

        - Clears any piece promotion prompt.
        - Selects the piece at the clicked position on the board.
        - If a piece is already chosen (i.e. a piece is being moved):
            - If the chosen piece is in the bag row (either row 0 or 10),
                attempts to drop it onto the board (handled by `drop_from_bag`).
            - Otherwise, attempts to move the chosen piece to the clicked
                position on the board (handled by `make_move`).
        - If no piece is chosen (i.e. selecting a piece to move), selects
            the clicked piece if it belongs to the current player.

        Args:
            col: The column index of the clicked position (1-based).
            row: The row index of the clicked position (1-based).
        """
        self.board.piece_to_be_promoted = None
        clicked_piece = self.board.select_piece(col, row)
        if self.chosenPiece is not None:  # moving a piece
            if self.chosenPiece.row in [0, 10]:
                self.drop_from_bag(col, row)
            else:
                self.make_move(col, row)
        else:  # selecting a piece
            if clicked_piece is not None and clicked_piece.owner == self.currentPlayer:
                self.chosenPiece = clicked_piece

    def click_bag(self, col, row):
        """
        Handles a mouse click on a player's bag.

        - Clears any piece promotion prompt.
        - Checks if the clicked position is on the current player's bag row
            (either row 0 or 10).
        - If it is, fetches the number of the clicked piece type from the bag
            and its representative piece.
        - If there are pieces of that type remaining in the bag:
            - Creates a deep copy of the representative piece.
            - Sets the new piece's position to the clicked position.
            - Updates the board and bag accordingly (piece added to the board,
                removed from the bag).
        - If there are no pieces of that type remaining, displays a message
            indicating this to the player.
        - If the clicked position is not on the current player's bag row,
            displays a message indicating this to the player.

        Args:
            col: The column index of the clicked position (1-based).
            row: The row index of the clicked position (1-based).
        """
        self.board.piece_to_be_promoted = None
        if ((row == 0 and self.currentPlayer == self.player2)
            or row == 10 and self.currentPlayer == self.player1):
            number_of_pieces = self.currentBag.content[col - 2][1]
            if number_of_pieces > 0:
                representative_piece = self.currentBag.content[col - 2][0]
                self.chosenPiece = copy.deepcopy(representative_piece)
                self.chosenPiece.col = col
                self.chosenPiece.row = row
            else:
                self.message = "You don't have this piece in your bag"
        else:
            if self.currentPlayer is not None:
                self.message = 'This is not your bag'

    def make_promotion(self):
        """
        Promotes a piece that is ready for promotion (indicated by
        `board.piece_to_be_promoted`).

        This function is called when the player presses the 'P' key
        after a piece has reached the other side of the board. It promotes
        the piece to a promoted version by calling the `board.promote_piece`
        method and then clears the `board.piece_to_be_promoted` flag.
        """
        if self.board.piece_to_be_promoted is not None:
            self.board.promote_piece(self.board.piece_to_be_promoted)
            self.board.piece_to_be_promoted = None

    def change_turn(self):
        """
        Switches the current player and updates the associated bag.

        This function is called after a successful move or piece capture.
        It changes the `currentPlayer` attribute to the other player and
        updates the `currentBag` attribute to the corresponding bag for the
        new current player.
        """
        if self.currentPlayer == self.player1:
            self.currentPlayer = self.player2
            self.currentBag = self.bag2
        else:
            self.currentPlayer = self.player1
            self.currentBag = self.bag1

    def save_to_file(self, winner: Player):
        """
        Saves the game result to a file.

        This function is called when the game is over. It opens the file
        "results.txt" in append mode, writes a line to the file containing
        the date and time, the names of the players, the winner's name,
        and the number of moves it took to complete the game, and then closes
        the file.

        Args:
            winner: The Player object representing the winner of the game.
        """
        f = open("results.txt", "a", encoding="utf-8")
        f.write(f"{datetime.now().replace(microsecond=0)} {self.player1.name} vs. {self.player2.name}, winner: {winner.name} in {self.number_of_moves} moves.\n")
        f.close()

    def update_top_score_file(self, top: int):
        """
        Updates the "top_10.txt" file with the top `top` scores from the "results.txt" file.

        This function reads the "results.txt" file, sorts its rows based on the 9th column (assumed to 
        contain numeric scores), and writes the top `top` rows to the "top_10.txt" file.

        Args:
            top (int): The number of top scores to write to the "top_10.txt" file. 
                    For example, if `top=10`, the top 10 rows will be written.

        Returns:
            None
        """
        rows = open("results.txt", "r", encoding="utf-8").readlines()
        sorted_rows = sorted(rows, key=lambda x: int(x.split()[8]), reverse=True)
        f_dest = open("top_10.txt", "w", encoding="utf-8")
        for row in sorted_rows[:top]:
            f_dest.write(row)

    def start_game(self):
        """
        The main loop of the game.

        This function initializes the game loop (`run` variable),
        creates a clock object (`clock`), and calls the `update` function
        to draw the initial game state. Then, it enters a loop that continues
        until the player quits the game. Inside the loop, it iterates through
        events in the event queue. It handles the following events:

        - QUIT: quits the game (`run` is set to False)
        - MOUSEBUTTONDOWN: handles mouse clicks on the board or bag
            (delegated to `click_board` or `click_bag` functions)
        - KEYDOWN: handles pressing the 'P' key to promote a pawn
            (delegated to `make_promotion` function)

        After handling events, the clock is ticked to maintain a consistent
        frame rate, and finally pygame.quit() is called to clean up resources
        when the game loop exits.
        """
        run = True
        clock = pygame.time.Clock()
        self.update(WIN)

        while run:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    col, row = self.get_field_from_mouse(pygame.mouse.get_pos())
                    if row in range(1, 10) and col in range(1, 10):
                        self.click_board(col, row)
                    elif row in [0, 10] and col in range(2, 9):
                        self.click_bag(col, row)
                    self.update(WIN)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        self.make_promotion()
                        self.update(WIN)
            clock.tick(FPS)
        pygame.quit()
