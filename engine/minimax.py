from engine.evaluator import evaluate


def minimax(board, depth, maximizing_player):

    if depth == 0 or board.is_game_over():
        return evaluate(board, board.current_player), None

    legal_moves = board.get_legal_moves()

    if not legal_moves:
        # パス
        new_board = board.copy()
        new_board.current_player *= -1

        return minimax(new_board, depth - 1, not maximizing_player)[0], None

    best_move = None

    if maximizing_player:

        best_score = -10**9

        for move in legal_moves:

            new_board = board.copy()
            new_board.apply_move(move)

            score = minimax(new_board, depth - 1, False)[0]

            if score > best_score:
                best_score = score
                best_move = move

        return best_score, best_move

    else:

        best_score = 10**9

        for move in legal_moves:

            new_board = board.copy()
            new_board.apply_move(move)

            score = minimax(new_board, depth - 1, True)[0]

            if score < best_score:
                best_score = score
                best_move = move

        return best_score, best_move


def alphabeta(board, depth, alpha, beta, maximizing):

    if depth == 0 or board.is_game_over():
        return evaluate(board, board.current_player), None

    legal_moves = board.get_legal_moves()

    if not legal_moves:
        new_board = board.copy()
        new_board.current_player *= -1

        return alphabeta(new_board, depth - 1, alpha, beta, not maximizing)[0], None

    best_move = None

    if maximizing:

        value = -10**9

        for move in legal_moves:

            new_board = board.copy()
            new_board.apply_move(move)

            score = alphabeta(new_board, depth - 1, alpha, beta, False)[0]

            if score > value:
                value = score
                best_move = move

            alpha = max(alpha, value)

            if alpha >= beta:
                break  # βカット

        return value, best_move

    else:

        value = 10**9

        for move in legal_moves:

            new_board = board.copy()
            new_board.apply_move(move)

            score = alphabeta(new_board, depth - 1, alpha, beta, True)[0]

            if score < value:
                value = score
                best_move = move

            beta = min(beta, value)

            if alpha >= beta:
                break  # αカット

        return value, best_move