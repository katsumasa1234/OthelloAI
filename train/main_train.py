import torch
import os

from model.othello_net import OthelloNet
from train.self_play import self_play
from train.trainer import train

def save_model(model, path="model.pth"):
    torch.save(model.state_dict(), path)

def load_model(model, path="model.pth"):
    if os.path.exists(path):
        model.load_state_dict(torch.load(path))
        print("model loaded")
    else:
        print("new model")

def main():
    model = OthelloNet()
    load_model(model)

    for iteration in range(100):
        print(f"\n=== Iteration {iteration} ===")

        data = self_play(model, iterations=100)
        print(f"self-play data: {len(data)}")

        train(model, data, epochs=5)

        save_model(model)

        print("model saved")

if __name__ == "__main__":
    main()