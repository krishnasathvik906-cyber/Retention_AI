"""
PyTorch Dataset wrapping the tabular features as a 1-channel "sequence"
so the same tensor can feed both the 1D-CNN and the LSTM branches of
the hybrid model (sequence length = number of features).
"""
import torch
from torch.utils.data import Dataset


class ChurnDataset(Dataset):
    def __init__(self, X, y=None):
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.float32) if y is not None else None

    def __len__(self):
        return self.X.shape[0]

    def __getitem__(self, idx):
        # shape: (1, num_features) -> treated as (channels=1, seq_len=num_features)
        x = self.X[idx].unsqueeze(0)
        if self.y is not None:
            return x, self.y[idx]
        return x
