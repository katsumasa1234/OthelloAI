import math
import numpy as np
from inference.agent_nn import predict

class Node:
    def __init__(self, board, parent=None, move=None, prior=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.children = []
        self.visits = 0
        self.value_sum = 0
        self.prior = prior

def uct_score(node, c=1.4):
    Q = node.value_sum / (node.visits + 1e-8)
    U = c * node.prior * math.sqrt(node.parent.visits) / (1 + node.visits)
    return Q + U

def select(node, c=1.4):
    best = max(node.children, key=lambda n: uct_score(n))
    return best

def expand(node, model):
    policy, value = predict(model, node.board)
    if value is None:
        value = 0.0

    legal_moves = node.board.get_legal_moves()

    for move in legal_moves:
        prior = policy[0][move].item()

        new_board = node.board.copy()
        new_board.apply_move(move)

        child = Node(new_board, parent=node, move=move, prior=prior)
        node.children.append(child)

    return value


def backpropagate(node, value):
    if value is None:
        value = 0.0

    while node is not None:
        node.visits += 1
        node.value_sum += value

        value = -value

        node = node.parent


def mcts_nn(root_board, model, iterations=200):

    root = Node(root_board)

    policy, _ = predict(model, root_board)
    legal_moves = root_board.get_legal_moves()

    for move in legal_moves:
        new_board = root_board.copy()
        new_board.apply_move(move)

        root.children.append(
            Node(new_board, parent=root, move=move)
        )

    # search
    for _ in range(iterations):
        node = root

        while node.children:
            node = select(node)

        value = expand(node, model)
        backpropagate(node, value)

    visit_counts = np.zeros(64, dtype=np.float32)

    for child in root.children:
        visit_counts[child.move] = child.visits

    if visit_counts.sum() > 0:
        visit_counts /= visit_counts.sum()

    best_move = np.argmax(visit_counts)

    return best_move, visit_counts