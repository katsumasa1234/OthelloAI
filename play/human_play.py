from engine.bitboard import BitBoard
from mcts.mcts import mcts_nn
from model.othello_net import OthelloNet
from pygame.locals import *
import os
import torch
import pygame
import sys
import time

BLACK = 1
WHITE = -1

BOARD_SIZE = 400
CELL_SIZE = BOARD_SIZE // 8
TEXT_AREA_HEIGHT = 50

COLOR_GREEN = (0, 128, 0)
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_YELLOW = (255, 255, 0)

FPS = 30
DELTA_TIME = 1 / FPS


def load_model(model, path="model.pth"):
    if os.path.exists(path):
        model.load_state_dict(torch.load(path))
        print("model loaded")
    else:
        print("new model")

def draw_board(screen, board, legal_moves):
    screen.fill(COLOR_GREEN)
    for x in range(8):
        for y in range(8):
            num = y * 8 + x
            piece = board.get_piece(num)
            pygame.draw.rect(screen, COLOR_BLACK, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)
            if piece == BLACK:
                pygame.draw.circle(screen, COLOR_BLACK, (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE // 2 - 5)
            elif piece == WHITE:
                pygame.draw.circle(screen, COLOR_WHITE, (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE // 2 - 5)
            
            if num in legal_moves:
                pygame.draw.circle(screen, COLOR_YELLOW, (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2), 5)
    
    screen.fill((255, 255, 255), (0, BOARD_SIZE, BOARD_SIZE, TEXT_AREA_HEIGHT))
    font = pygame.font.SysFont(None, TEXT_AREA_HEIGHT - 10)
    if board.is_game_over():
        winner = board.get_winner()
        if winner == 0:
            text = font.render("Game Over: Draw", True, COLOR_BLACK)
        elif winner == BLACK:
            text = font.render("Game Over: You Win!", True, COLOR_BLACK)
        else:
            text = font.render("Game Over: AI Wins!", True, COLOR_BLACK)
    elif len(legal_moves) == 0:
        text = font.render("PASS", True, COLOR_BLACK)
    elif board.current_player == BLACK:
        text = font.render("Your turn (Black)", True, COLOR_BLACK)
    else:
        text = font.render("AI's turn (White)", True, COLOR_BLACK)
    screen.blit(text, (10, BOARD_SIZE + 10))
    
    pygame.display.update()


def human_play(model, iterations=200):
    pygame.init()
    screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE + TEXT_AREA_HEIGHT))
    pygame.display.set_caption("OthelloAI")

    board = BitBoard()
    skip_draw = 0

    while True:
        legal_moves = board.get_legal_moves()

        if skip_draw > 0:
            skip_draw -= 1
        else:
            draw_board(screen, board, legal_moves)
            if not board.is_game_over():
                if len(legal_moves) == 0:
                    skip_draw = FPS * 1
                    board.current_player *= -1
                elif board.current_player == WHITE:
                    skip_draw = FPS * 1

        if board.current_player == WHITE and not board.is_game_over():
            move, _ = mcts_nn(board, model, iterations)
            board.apply_move(int(move))
            continue

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == MOUSEBUTTONDOWN and board.current_player == BLACK and not board.is_game_over():
                x, y = event.pos
                move = (y // CELL_SIZE) * 8 + (x // CELL_SIZE)
                if board.is_legal_move(move):
                    board.apply_move(move)
                    continue
        

        time.sleep(DELTA_TIME)

if __name__ == "__main__":
    model = OthelloNet()
    load_model(model)
    human_play(model)