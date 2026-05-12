from engine.bitboard import BLACK, WHITE

POSITION_WEIGHTS = [

    100, -20, 10,  5,  5, 10, -20, 100,
    -20, -50, -2, -2, -2, -2, -50, -20,
    10,  -2, -1, -1, -1, -1,  -2,  10,
    5,  -2, -1, -1, -1, -1,  -2,   5,
    5,  -2, -1, -1, -1, -1,  -2,   5,
    10,  -2, -1, -1, -1, -1,  -2,  10,
    -20, -50, -2, -2, -2, -2, -50, -20,
    100, -20, 10,  5,  5, 10, -20, 100,
]


def evaluate(board, player):
    score = 0
    for pos in range(64):
        piece = board.get_piece(pos)

        if piece == player:
            score += POSITION_WEIGHTS[pos]
        elif piece == -player:
            score -= POSITION_WEIGHTS[pos]

    return score