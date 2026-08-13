"""1D-CNN feature extractor over tabular features treated as a sequence."""
import torch
import torch.nn as nn
from .. import config


class CNN1DBranch(nn.Module):
    def __init__(self, num_features: int, dropout: float = config.DROPOUT):
        super().__init__()
        c1, c2 = config.CNN_CHANNELS
        k = config.CNN_KERNEL_SIZE
        pad = k // 2

        self.conv_block = nn.Sequential(
            nn.Conv1d(1, c1, kernel_size=k, padding=pad),
            nn.BatchNorm1d(c1),
            nn.ReLU(),
            nn.Dropout(dropout),

            nn.Conv1d(c1, c2, kernel_size=k, padding=pad),
            nn.BatchNorm1d(c2),
            nn.ReLU(),
            nn.Dropout(dropout),
        )
        self.pool = nn.AdaptiveAvgPool1d(1)
        self.out_dim = c2

    def forward(self, x):
        # x: (batch, 1, num_features)
        h = self.conv_block(x)          # (batch, c2, num_features)
        h = self.pool(h).squeeze(-1)    # (batch, c2)
        return h


class CNN1DClassifier(nn.Module):
    """Standalone 1D-CNN classifier (used for ablation / comparison)."""

    def __init__(self, num_features: int, dropout: float = config.DROPOUT):
        super().__init__()
        self.branch = CNN1DBranch(num_features, dropout)
        self.head = nn.Sequential(
            nn.Linear(self.branch.out_dim, 32),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(32, 1),
        )

    def forward(self, x):
        h = self.branch(x)
        return self.head(h).squeeze(-1)
