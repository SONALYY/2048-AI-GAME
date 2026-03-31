from game import Game2048

game = Game2048()

print("Initial board:")
print(game.board)

game.move("left")
print("\nAfter moving left:")
print(game.board)

print("\nScore:", game.score)
print("Game Over:", game.is_game_over())