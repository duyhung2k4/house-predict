from pathlib import Path

import joblib
import torch
import torch.nn as nn
from safetensors.torch import load_file

class HousePriceModel(nn.Module):
    def __init__(self):
        super().__init__()
        
        self.network = nn.Sequential(
            nn.Linear(3, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1)
        )

    def forward(self, x):
        return self.network(x)

class LoadModel():
    def __init__(self):
        model = HousePriceModel()
        model.load_state_dict(load_file(("model/model.safetensors")))
        model.eval()
        self.model = model

        x_scaler = joblib.load("model/x_scaler.pkl")
        y_scaler = joblib.load("model/y_scaler.pkl")
        self.x_scaler = x_scaler
        self.y_scaler = y_scaler

    def predict(self, X):
        X_scaled = self.x_scaler.transform(X)
        X_tensor = torch.tensor(X_scaled, dtype=torch.float32)

        with torch.no_grad():
            y_scaled = self.model(X_tensor).numpy()

        return self.y_scaler.inverse_transform(y_scaled)[0][0]