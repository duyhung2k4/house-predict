import numpy as np
import json

class LoadModel:
    def __init__(self):
        self._load_model()

    def _load_model(self):
        with open("model/data.json", "r") as f:
            model_data = json.load(f)
        self.weights = np.array(model_data["weights"])
        self.bias = np.array(model_data["bias"])
        self.x_mean = np.array(model_data["x_mean"])
        self.x_std = np.array(model_data["x_std"])
        self.y_mean = np.array(model_data["y_mean"])
        self.y_std = np.array(model_data["y_std"])
    
    def get_model(self):
        return {
            "weights": self.weights,
            "bias": self.bias,
            "x_mean": self.x_mean,
            "x_std": self.x_std,
            "y_mean": self.y_mean,
            "y_std": self.y_std,
        }

    def predict(self, X):
        X_scaled = (X - self.x_mean) / self.x_std
        y_pred_scaled = X_scaled @ self.weights + self.bias
        y_pred = y_pred_scaled * self.y_std + self.y_mean
        return y_pred[0][0]