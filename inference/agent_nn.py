def predict(model, board):
    from utils.features import board_to_tensor
    x = board_to_tensor(board)
    policy, value = model(x)
    policy = policy.softmax(dim=1)

    return policy, value.item()