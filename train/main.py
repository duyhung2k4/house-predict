import torch
import torch.nn as nn
import pandas as pd
import joblib
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from safetensors.torch import save_file

BASE_DIR = Path(__file__).resolve().parent

data = pd.read_csv(BASE_DIR / "data.csv")
X_train, X_test, Y_train, Y_test = train_test_split(data[["area_m2", "bedrooms", "house_age_years"]].values, data["price_million_vnd"].values, test_size=0.2, random_state=42)


x_scaler = StandardScaler()
y_scaler = StandardScaler()
X_train = torch.tensor(x_scaler.fit_transform(X_train), dtype=torch.float32)
Y_train = torch.tensor(y_scaler.fit_transform(Y_train.reshape(-1, 1)), dtype=torch.float32)
X_test = torch.tensor(x_scaler.transform(X_test), dtype=torch.float32)
Y_test = torch.tensor(y_scaler.transform(Y_test.reshape(-1, 1)), dtype=torch.float32)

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


model = HousePriceModel()

criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

epochs = 2000

for epoce in range(epochs):
    model.train()

    outputs = model(X_train)
    loss = criterion(outputs, Y_train)

    
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if (epoce + 1) % 200 == 0:
        print(f"Epoch [{epoce+1}/{epochs}] Loss: {loss.item()}")

model.eval()
with torch.no_grad():
    predictions = model(X_test)
    test_loss = criterion(predictions, Y_test)
    print(f"Test Loss: {test_loss.item()}")

save_file(model.state_dict(), "model/model.safetensors")
joblib.dump(x_scaler, "model/x_scaler.pkl")
joblib.dump(y_scaler, "model/y_scaler.pkl")

