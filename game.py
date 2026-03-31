import random
import numpy as np


class Game2048:
    def __init__(self):
        self.size = 4
        self.board = np.zeros((self.size, self.size), dtype=int)
        self.score = 0
        self.add_random_tile()
        self.add_random_tile()

    def reset(self):
        self.board = np.zeros((self.size, self.size), dtype=int)
        self.score = 0
        self.add_random_tile()
        self.add_random_tile()

    def add_random_tile(self):
        empty_cells = list(zip(*np.where(self.board == 0)))
        if empty_cells:
            row, col = random.choice(empty_cells)
            self.board[row][col] = 2 if random.random() < 0.9 else 4

    def compress(self, row):
        new_row = row[row != 0]
        new_row = np.pad(new_row, (0, self.size - len(new_row)), mode='constant')
        return new_row

    def merge(self, row):
        row = row.copy()
        for i in range(self.size - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False
        new_board = np.zeros_like(self.board)

        for i in range(self.size):
            row = self.board[i]
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            new_board[i] = final

            if not np.array_equal(self.board[i], final):
                moved = True

        self.board = new_board
        return moved

    def move_right(self):
        self.board = np.fliplr(self.board)
        moved = self.move_left()
        self.board = np.fliplr(self.board)
        return moved

    def move_up(self):
        self.board = self.board.T
        moved = self.move_left()
        self.board = self.board.T
        return moved

    def move_down(self):
        self.board = self.board.T
        moved = self.move_right()
        self.board = self.board.T
        return moved

    def move(self, direction):
        direction = direction.lower()
        moved = False

        if direction == "left":
            moved = self.move_left()
        elif direction == "right":
            moved = self.move_right()
        elif direction == "up":
            moved = self.move_up()
        elif direction == "down":
            moved = self.move_down()

        if moved:
            self.add_random_tile()

        return moved

    def get_empty_cells(self):
        return list(zip(*np.where(self.board == 0)))

    def can_move(self):
        if np.any(self.board == 0):
            return True

        for i in range(self.size):
            for j in range(self.size - 1):
                if self.board[i][j] == self.board[i][j + 1]:
                    return True
                if self.board[j][i] == self.board[j + 1][i]:
                    return True
        return False

    def is_game_over(self):
        return not self.can_move()

    def get_max_tile(self):
        return int(np.max(self.board))

    def clone(self):
        new_game = Game2048()
        new_game.board = self.board.copy()
        new_game.score = self.score
        return new_game