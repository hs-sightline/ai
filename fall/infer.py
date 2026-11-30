"""Load fall/model/fall_classifier.pt and score a live pose stream.

Not wired into app/live.py yet: the rules in app/incidents.py still decide what is saved.
Usage:
    clf = FallClassifier()
    prob = clf.update(pose_result['poses'], t)   # None until 1.5 s of poses are buffered
    if clf.is_fall(prob, t): ...
"""
from collections import deque
from pathlib import Path

import numpy as np
import torch

from fall.features import primary_pose, window_features
from fall.train import FallNet

MODEL = Path(__file__).resolve().parent / 'model' / 'fall_classifier.pt'
# Stream decision picked on the cross-validation predictions (model/metrics.json "decision"):
# a single high window is not enough, the probability must stay high for about 0.8 s.
DECISION_THRESHOLD = 0.95
HOLD_SECONDS = 0.8


class FallClassifier:
    def __init__(self, path=MODEL):
        checkpoint = torch.load(path, map_location='cpu', weights_only=True)
        self.config = checkpoint['config']
        self.model = FallNet(self.config['features'], self.config['width'])
        self.model.load_state_dict(checkpoint['state_dict'])
        self.model.eval()
        self.buffer = deque(maxlen=self.config['frames'])
        self.next_t = None
        self.high_since = None

    def update(self, poses, t):
        """Feed every frame; samples at the training fps and returns the fall probability."""
        if self.next_t is not None and t + 1e-6 < self.next_t:
            return None
        self.next_t = t + 1 / self.config['fps']
        self.buffer.append(primary_pose(poses))
        if len(self.buffer) < self.config['frames']:
            return None
        return self.score(list(self.buffer))

    @torch.no_grad()
    def score(self, poses):
        x = torch.tensor(window_features(poses)[None].astype(np.float32))
        return float(torch.sigmoid(self.model(x))[0])

    def is_fall(self, probability, t):
        """True once the probability has stayed >= DECISION_THRESHOLD for HOLD_SECONDS."""
        if probability is None:
            return False
        if probability < DECISION_THRESHOLD:
            self.high_since = None
            return False
        if self.high_since is None:
            self.high_since = t
        return t - self.high_since >= HOLD_SECONDS
