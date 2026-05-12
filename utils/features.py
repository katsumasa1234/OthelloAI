import numpy as np
import torch

def board_to_tensor(board):
    black = np.zeros((8, 8), dtype=np.float32)
    white = np.zeros((8, 8), dtype=np.float32)
    turn = np.full((8, 8), board.current_player, dtype=np.float32)

    for pos in range(64):
        x = pos % 8
        y = pos // 8

        piece = board.get_piece(pos)

        if piece == 1:
            black[y][x] = 1
        elif piece == -1:
            white[y][x] = 1
    
    tensor = np.stack([black, white, turn], axis=0)

    return torch.tensor(tensor).unsqueeze(0)