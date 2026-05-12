from engine.bitboard import BitBoard
import random

board = BitBoard()

while not board.is_game_over():
    moves = board.get_legal_moves()
    if len(moves) == 0:
        continue

    move = random.choice(moves)
    board.display(moves)
    board.apply_move(move)
    board.current_player *= -1
    print()