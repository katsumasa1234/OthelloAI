import numpy as np
from engine.bitboard import BitBoard
from mcts.mcts import mcts_nn
from utils.features import board_to_tensor

def self_play(model, iterations=100):
    board = BitBoard()
    data = []

    while not board.is_game_over():
        state = board.copy()

        move, policy = mcts_nn(board, model, iterations)

        data.append({
            "board": board_to_tensor(state),
            "policy": policy,
            "player": board.current_player
        })

        board.apply_move(int(move))

        if not board.get_legal_moves():
            board.current_player *= -1
    
    winner = board.get_winner()

    training_data = []

    for item in data:
        if winner == 0:
            value = 0
        else:
            value = 1 if item["player"] == winner else -1

        training_data.append({
            "board": item["board"],
            "policy": item["policy"],
            "value": value
        })
    
    return training_data
