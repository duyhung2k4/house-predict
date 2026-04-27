import pandas as pd
import numpy as np
import json

data = pd.read_csv('train/data.csv')
X = data[["area_m2", "bedrooms", "house_age_years"]].to_numpy().reshape(-1, 3)
Y = data["price_million_vnd"].to_numpy().reshape(-1, 1)

X_train = X[:40]
Y_train = Y[:40]
X_test = X[40:]
Y_test = Y[40:]

# scaler for training data
X_train_mean = X_train.mean(axis=0)
X_train_std = X_train.std(axis=0)
X_train_scaled = (X_train - X_train_mean) / X_train_std

Y_train_mean = Y_train.mean(axis=0)
Y_train_std = Y_train.std(axis=0)
Y_train_scaled = (Y_train - Y_train_mean) / Y_train_std
W = np.random.randn(3, 1)
b = np.random.randn(1)

lr = 0.01
epochs = 1000

for epoch in range(epochs):
    y_pred = X_train_scaled @ W + b # z
    loss = np.mean((y_pred - Y_train_scaled) ** 2)

    dL_dy_pred = 2 * (y_pred - Y_train_scaled) # Sz
    dL_dW = X_train_scaled.T @ dL_dy_pred # Sz x input(z) <=> input(x).T @ Sz
    dL_db = np.sum(dL_dy_pred, axis=0)
    
    W -= lr * dL_dW
    b -= lr * dL_db
    
    if epoch % 100 == 0:
        print(f"Epoch {epoch}, Loss: {loss}")

model = {
    "weights": W.tolist(),
    "bias": b.tolist(),
    "x_mean": X_train_mean.tolist(),
    "x_std": X_train_std.tolist(),
    "y_mean": Y_train_mean.tolist(),
    "y_std": Y_train_std.tolist(),
}

with open("model/data.json", "w") as f:
    json.dump(model, f, indent=4)