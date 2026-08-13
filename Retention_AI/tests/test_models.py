"""Shape/forward-pass tests for the deep models — run with: pytest tests/"""
import sys
from pathlib import Path
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from AI_and_ML.src.models.cnn1d import CNN1DClassifier
from AI_and_ML.src.models.lstm import LSTMClassifier
from AI_and_ML.src.models.hybrid import CNNLSTMHybrid

NUM_FEATURES = 22
BATCH = 8


def _dummy_batch():
    return torch.randn(BATCH, 1, NUM_FEATURES)


def test_cnn1d_forward_shape():
    model = CNN1DClassifier(NUM_FEATURES)
    out = model(_dummy_batch())
    assert out.shape == (BATCH,)


def test_lstm_forward_shape():
    model = LSTMClassifier(NUM_FEATURES)
    out = model(_dummy_batch())
    assert out.shape == (BATCH,)


def test_hybrid_forward_shape_and_proba():
    model = CNNLSTMHybrid(NUM_FEATURES)
    x = _dummy_batch()
    logits = model(x)
    assert logits.shape == (BATCH,)
    proba = model.predict_proba(x)
    assert torch.all((proba >= 0) & (proba <= 1))
