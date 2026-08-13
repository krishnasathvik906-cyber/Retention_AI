"""LSTM branch that reads the feature vector as a sequence of timesteps,
capturing sequential dependencies between engineered features
(e.g. tenure trajectory, billing behavior ordering)."""
import torch
import torch.nn as nn
from .. import config


class LSTMBranch(nn.Module):
    def __init__(self, num_features: int, dropout: float = config.DROPOUT):
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=1,
            hidden_size=config.LSTM_HIDDEN_SIZE,
            num_layers=config.LSTM_NUM_LAYERS,
            batch_first=True,
            dropout=dropout if config.LSTM_NUM_LAYERS > 1 else 0.0,
            bidirectional=True,
        )
        self.out_dim = config.LSTM_HIDDEN_SIZE * 2

    def forward(self, x):
        # x: (batch, 1, num_features) -> (batch, num_features, 1) as a sequence
        seq = x.permute(0, 2, 1)
        _, (h_n, _) = self.lstm(seq)
        # concat last layer's forward + backward hidden states
        h_forward = h_n[-2]
        h_backward = h_n[-1]
        return torch.cat([h_forward, h_backward], dim=-1)


class LSTMClassifier(nn.Module):
    """Standalone LSTM classifier (used for ablation / comparison)."""

    def __init__(self, num_features: int, dropout: float = config.DROPOUT):
        super().__init__()
        self.branch = LSTMBranch(num_features, dropout)
        self.head = nn.Sequential(
            nn.Linear(self.branch.out_dim, 32),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(32, 1),
        )

    def forward(self, x):
        h = self.branch(x)
        return self.head(h).squeeze(-1)
