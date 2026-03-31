import numpy as np
import copy
import math


class AI2048:
    def __init__(self, depth=3):
        self.depth = depth
        self.directions = ["up", "down", "left", "right"]

    def get_best_move(self, game):
        best_score = -float("inf")
        best_move = None

        for move in self.directions:
            temp_game = copy.deepcopy(game)
            moved = temp_game.move(move)

            if not moved:
                continue

            score = self.expectimax(temp_game, self.depth - 1, is_chance_node=True)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def expectimax(self, game, depth, is_chance_node):
        if depth == 0 or game.is_game_over():
            return self.evaluate(game.board)

        if is_chance_node:
            empty_cells = game.get_empty_cells()
            if not empty_cells:
                return self.evaluate(game.board)

            expected_score = 0
            total_probability = 0

            for row, col in empty_cells:
                for tile_value, probability in [(2, 0.9), (4, 0.1)]:
                    temp_game = copy.deepcopy(game)
                    temp_game.board[row][col] = tile_value

                    score = self.expectimax(temp_game, depth - 1, is_chance_node=False)
                    expected_score += probability * score
                    total_probability += probability

            return expected_score / len(empty_cells) if empty_cells else 0

        else:
            best_score = -float("inf")

            for move in self.directions:
                temp_game = copy.deepcopy(game)
                moved = temp_game.move(move)

                if not moved:
                    continue

                score = self.expectimax(temp_game, depth - 1, is_chance_node=True)
                best_score = max(best_score, score)

            if best_score == -float("inf"):
                return self.evaluate(game.board)

            return best_score

    def evaluate(self, board):
        board = np.array(board)

        empty_cells = np.sum(board == 0)
        max_tile = np.max(board)

        smoothness = self.calculate_smoothness(board)
        monotonicity = self.calculate_monotonicity(board)
        corner_bonus = self.calculate_corner_bonus(board)

        return (
            empty_cells * 300
            + monotonicity * 120
            - smoothness * 0.8
            + math.log(max_tile + 1) * 100
            + corner_bonus * 200
        )

    def calculate_smoothness(self, board):
        smoothness = 0
        for i in range(4):
            for j in range(3):
                if board[i][j] != 0 and board[i][j + 1] != 0:
                    smoothness += abs(board[i][j] - board[i][j + 1])
                if board[j][i] != 0 and board[j + 1][i] != 0:
                    smoothness += abs(board[j][i] - board[j + 1][i])
        return smoothness

    def calculate_monotonicity(self, board):
        score = 0

        for row in board:
            if all(row[i] >= row[i + 1] for i in range(3)) or all(row[i] <= row[i + 1] for i in range(3)):
                score += 1

        for col in board.T:
            if all(col[i] >= col[i + 1] for i in range(3)) or all(col[i] <= col[i + 1] for i in range(3)):
                score += 1

        return score

    def calculate_corner_bonus(self, board):
        max_tile = np.max(board)
        corners = [board[0][0], board[0][3], board[3][0], board[3][3]]
        return 1 if max_tile in corners else 0