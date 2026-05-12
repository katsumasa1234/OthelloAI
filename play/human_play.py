from engine.bitboard import BitBoard
from mcts.mcts import mcts_nn
from model.othello_net import OthelloNet
import os
import torch

BLACK = 1
WHITE = -1

def load_model(model, path="model.pth"):
    if os.path.exists(path):
        model.load_state_dict(torch.load(path))
        print("model loaded")
    else:
        print("new model")

def human_play(model, iterations=200):
    board = BitBoard()

    while not board.is_game_over():

        board.display()

        if len(board.get_legal_moves()) == 0:
            print("PASS")
            board.current_player *= -1
            continue

        if board.current_player == BLACK:
            try:
                print(board.get_legal_moves())
                move = int(input("move (0-63): "))

                if not board.is_legal_move(move):
                    print("illegal")
                    continue
            except:
                print("illegal")
                continue
        else:

            print("AI thinking...")
            move, _ = mcts_nn(board, model, iterations)
        
        board.apply_move(int(move))

    board.display()

    winner = board.get_winner()

    print("winner = ", "player" if winner == BLACK else "AI")

if __name__ == "__main__":
    model = OthelloNet()
    load_model(model)
    human_play(model)