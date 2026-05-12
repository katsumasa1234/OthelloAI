from engine.minimax import alphabeta

def choose_move(board, depth=3):
    _, move = alphabeta(
        board,
        depth,
        alpha=-10**9,
        beta=10**9,
        maximizing=True
    )

    return move