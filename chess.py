# Simple Terminal Chess Game
# Written by Bobby Dhir

import copy

class Chess:
    def __init__(self):
        self.board = [
            list("rnbqkbnr"),
            list("pppppppp"),
            list("........"),
            list("........"),
            list("........"),
            list("........"),
            list("PPPPPPPP"),
            list("RNBQKBNR")
        ]
        self.turn = "white"

    def print_board(self):
        print("\n  a b c d e f g h")
        for i in range(8):
            print(8 - i, end=" ")
            for j in range(8):
                print(self.board[i][j], end=" ")
            print()
        print()

    def convert(self, pos):
        col = ord(pos[0]) - ord('a')
        row = 8 - int(pos[1])
        return row, col

    def is_valid_move(self, start, end):
        sr, sc = self.convert(start)
        er, ec = self.convert(end)

        piece = self.board[sr][sc]
        target = self.board[er][ec]

        if piece == ".":
            return False

        if self.turn == "white" and not piece.isupper():
            return False
        if self.turn == "black" and not piece.islower():
            return False

        dr = er - sr
        dc = ec - sc

        # Pawn
        if piece.lower() == "p":
            direction = -1 if piece.isupper() else 1
            if dc == 0 and dr == direction and target == ".":
                return True
            if abs(dc) == 1 and dr == direction and target != ".":
                return True

        # Rook
        if piece.lower() == "r":
            if sr == er or sc == ec:
                return True

        # Bishop
        if piece.lower() == "b":
            if abs(dr) == abs(dc):
                return True

        # Queen
        if piece.lower() == "q":
            if sr == er or sc == ec or abs(dr) == abs(dc):
                return True

        # Knight
        if piece.lower() == "n":
            if (abs(dr), abs(dc)) in [(2,1),(1,2)]:
                return True

        # King
        if piece.lower() == "k":
            if abs(dr) <= 1 and abs(dc) <= 1:
                return True

        return False

    def move(self, start, end):
        if not self.is_valid_move(start, end):
            print("Invalid move!")
            return False

        sr, sc = self.convert(start)
        er, ec = self.convert(end)

        self.board[er][ec] = self.board[sr][sc]
        self.board[sr][sc] = "."

        self.turn = "black" if self.turn == "white" else "white"
        return True

    def king_exists(self, color):
        king = "K" if color == "white" else "k"
        for row in self.board:
            if king in row:
                return True
        return False

    def check_game_over(self):
        if not self.king_exists("white"):
            print("Black wins!")
            return True
        if not self.king_exists("black"):
            print("White wins!")
            return True
        return False


# Main Game Loop
game = Chess()

while True:
    game.print_board()
    print(f"{game.turn.capitalize()}'s turn")
    move_input = input("Enter move (e2 e4) or 'quit': ")

    if move_input.lower() == "quit":
        break

    try:
        start, end = move_input.split()
        game.move(start, end)
        if game.check_game_over():
            game.print_board()
            break
    except:
        print("Invalid input format. Example: e2 e4")