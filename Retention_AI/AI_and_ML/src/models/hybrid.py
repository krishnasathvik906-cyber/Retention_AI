"""
CNN-LSTM hybrid: 1D-CNN extracts local feature-interaction patterns,
LSTM captures sequential structure across the feature vector; both
representations are concatenated and passed through a dense head.
Trained end-to-end with AdamW.
"""
import torch
import torch.nn as nn
from .cnn1d import CNN1DBranch
from .lstm import LSTMBranch
from .. import config


class CNNLSTMHybrid(nn.Module):
    def __init__(self, num_features: int, dropout: float = config.DROPOUT):
        super().__init__()
        self.cnn = CNN1DBranch(num_features, dropout)
        self.lstm = LSTMBranch(num_features, dropout)

        fused_dim = self.cnn.out_dim + self.lstm.out_dim
        self.head = nn.Sequential(
            nn.Linear(fused_dim, 64),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(64, 16),
            nn.ReLU(),
            nn.Linear(16, 1),
        )

    def forward(self, x):
        # x: (batch, 1, num_features)
        cnn_feat = self.cnn(x)
        lstm_feat = self.lstm(x)
        fused = torch.cat([cnn_feat, lstm_feat], dim=-1)
        logits = self.head(fused).squeeze(-1)
        return logits

    def predict_proba(self, x):
        with torch.no_grad():
            logits = self.forward(x)
            return torch.sigmoid(logits)
