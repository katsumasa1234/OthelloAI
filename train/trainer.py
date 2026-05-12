import torch
import torch.nn as nn
import torch.optim as optim

def train(model, data, epochs=5, lr=1e-3):
    optimizer = optim.Adam(model.parameters(), lr=lr)
    policy_loss_fn = nn.CrossEntropyLoss()
    value_loss_fn = nn.MSELoss()

    model.train()

    for epoch in range(epochs):
        total_loss = 0

        for sample in data:
            board = sample["board"]
            policy_target = torch.tensor(sample["policy"])
            value_target = sample["value"]

            policy_pred, value_pred = model(board)

            policy_loss = -(policy_target * torch.log_softmax(policy_pred, dim=1)).sum()
            value_loss = value_loss_fn(value_pred.squeeze(), torch.tensor(value_target, dtype=torch.float32))

            loss = policy_loss + value_loss

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            total_loss += loss.item()
        
        print(f"Epoch {epoch}, Loss: {total_loss:.4f}")