"""Train the pose-sequence fall classifier on GMDCSA24 and compare it with the current rules.

Evaluation is leave-one-subject-out: train on 3 actors, test on the 4th, repeat 4 times, so
every score comes from a person the model never saw. The shipped model is then trained on
all 4 subjects with the same settings. Run after fall/extract_poses.py (see fall/colab/).
"""
import json
import random
import sys
import types
from pathlib import Path

import numpy as np
import torch
from torch import nn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app.incidents import IncidentTracker  # noqa: E402
from fall.extract_poses import POSES  # noqa: E402
from fall.features import FEATURES, FPS, FRAMES, mirror, primary_pose, window_features  # noqa: E402
from fall.gmdcsa24 import SUBJECTS, load_index  # noqa: E402

OUT = Path(__file__).resolve().parent / 'model'
STRIDE = 2           # frames between window starts (0.2 s)
POSITIVE = 0.5       # share of the window inside a labelled fall
IGNORE = 0.1         # windows with 10-50 % overlap are ambiguous and left out of training
THRESHOLD = 0.5
EPOCHS = 60
SEED = 7


class FallNet(nn.Module):
    """Two temporal convolutions over the 1.5 s pose window, max-pooled to one fall logit."""

    def __init__(self, features=FEATURES, width=64):
        super().__init__()
        self.body = nn.Sequential(
            nn.Conv1d(features, width, 3, padding=1), nn.ReLU(), nn.Dropout(0.2),
            nn.Conv1d(width, width, 3, padding=1), nn.ReLU(),
        )
        self.head = nn.Linear(width, 1)

    def forward(self, x):  # x: (batch, FRAMES, FEATURES)
        return self.head(self.body(x.transpose(1, 2)).amax(dim=2)).squeeze(1)


def load_video(row):
    data = json.loads((POSES / f'{row["id"]}.json').read_text(encoding='utf-8'))
    return [f['t'] for f in data['frames']], [f['poses'] for f in data['frames']]


def windows(row, times, frames):
    """(features, label or None for ambiguous, end time) for every window of one video."""
    people = [primary_pose(p) for p in frames]
    if len(people) < FRAMES:
        pad = FRAMES - len(people)
        people = [None] * pad + people
        times = [times[0] - (pad - i) / FPS for i in range(pad)] + list(times) if times else [i / FPS for i in range(FRAMES)]
    result = []
    for start in range(0, len(people) - FRAMES + 1, STRIDE):
        t0, t1 = times[start], times[start] + FRAMES / FPS
        overlap = sum(max(0.0, min(t1, b) - max(t0, a)) for a, b in row['falls']) / (t1 - t0)
        label = 1 if overlap >= POSITIVE else 0 if overlap < IGNORE else None
        result.append((window_features(people[start:start + FRAMES]), label, round(times[start + FRAMES - 1], 2)))
    return result


def seed_all(seed):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)


def augment(batch):
    batch = batch.copy()
    for i in range(len(batch)):
        if random.random() < 0.5:
            batch[i] = mirror(batch[i])
        scale = random.uniform(0.9, 1.1)
        xy = batch[i, :, :99].reshape(FRAMES, 33, 3)
        xy[:, :, :2] = xy[:, :, :2] * scale + np.random.normal(0, 0.02, xy[:, :, :2].shape)
        batch[i, :, :99] = xy.reshape(FRAMES, -1) * (batch[i, :, -1:] > 0)
    return batch


def fit(x, y, device):
    seed_all(SEED)
    model = FallNet().to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4)
    loss_fn = nn.BCEWithLogitsLoss(pos_weight=torch.tensor((y == 0).sum() / max(1, (y == 1).sum()), device=device))
    order = np.arange(len(x))
    for _ in range(EPOCHS):
        model.train()
        np.random.shuffle(order)
        for i in range(0, len(order), 64):
            idx = order[i:i + 64]
            xb = torch.tensor(augment(x[idx]), device=device)
            yb = torch.tensor(y[idx], dtype=torch.float32, device=device)
            optimizer.zero_grad()
            loss_fn(model(xb), yb).backward()
            optimizer.step()
    return model.eval()


@torch.no_grad()
def predict(model, x, device):
    if len(x) == 0:
        return np.zeros(0)
    return torch.sigmoid(model(torch.tensor(x, device=device))).cpu().numpy()


def auc(labels, scores):
    labels, scores = np.asarray(labels), np.asarray(scores)
    pos, neg = scores[labels == 1], scores[labels == 0]
    if not len(pos) or not len(neg):
        return None
    return float((pos[:, None] > neg[None, :]).mean() + 0.5 * (pos[:, None] == neg[None, :]).mean())


def rate(hits, total):
    return {'count': f'{hits}/{total}', 'rate': round(hits / total, 3) if total else None}


def rule_replay(times, frames):
    """Run the live rules (app/incidents.py) over the same poses; True if a fall candidate fires."""
    config = types.SimpleNamespace(roi=(0.0, 0.0, 1.0, 1.0), detect_falls=True, detect_presence=False, presence_seconds=1e9)
    tracker = IncidentTracker(config)
    for t, poses in zip(times, frames):
        _, events = tracker.update([dict(p) for p in poses], t)
        if any(e['kind'] == 'fall_candidate' for e in events):
            return True
    return False


def video_scores(rows, probs_by_video, rules_by_video, threshold):
    report = {}
    for name, detect in (('classifier', lambda r: max(probs_by_video[r['id']], default=0) >= threshold),
                         ('rules', lambda r: rules_by_video[r['id']])):
        falls = [r for r in rows if r['category'] == 'Fall']
        adl = [r for r in rows if r['category'] == 'ADL']
        caught = sum(detect(r) for r in falls)
        false_alarms = sum(detect(r) for r in adl)
        report[name] = {'fall_videos_detected': rate(caught, len(falls)),
                        'adl_videos_false_alarm': rate(false_alarms, len(adl))}
    return report


def main():
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    rows = load_index()
    data, rules = {}, {}
    for row in rows:
        times, frames = load_video(row)
        data[row['id']] = windows(row, times, frames)
        rules[row['id']] = rule_replay(times, frames)

    def arrays(selected):
        items = [w for r in selected for w in data[r['id']] if w[1] is not None]
        return np.stack([w[0] for w in items]).astype(np.float32), np.array([w[1] for w in items], dtype=np.int64)

    folds, probs_by_video, window_labels, window_probs = [], {}, [], []
    for held_out in SUBJECTS:
        train_rows = [r for r in rows if r['subject'] != held_out]
        test_rows = [r for r in rows if r['subject'] == held_out]
        x, y = arrays(train_rows)
        model = fit(x, y, device)
        for r in test_rows:
            feats = np.stack([w[0] for w in data[r['id']]]).astype(np.float32)
            probs = predict(model, feats, device)
            probs_by_video[r['id']] = [float(p) for p in probs]
            for (_, label, _), p in zip(data[r['id']], probs):
                if label is not None:
                    window_labels.append(label); window_probs.append(float(p))
        folds.append({'held_out_subject': held_out, 'train_windows': int(len(y)), 'train_fall_windows': int(y.sum()),
                      **video_scores(test_rows, probs_by_video, rules, THRESHOLD)})
        print(json.dumps(folds[-1], ensure_ascii=False), flush=True)

    labels, probs = np.array(window_labels), np.array(window_probs)
    predicted = probs >= THRESHOLD
    tp = int((predicted & (labels == 1)).sum()); fp = int((predicted & (labels == 0)).sum())
    fn = int((~predicted & (labels == 1)).sum())
    metrics = {
        'dataset': 'GMDCSA24 (4 subjects, 160 videos: 79 Fall, 81 ADL), acted falls',
        'evaluation': 'leave-one-subject-out, threshold 0.5 fixed in advance',
        'window': {'seconds': FRAMES / FPS, 'fps': FPS, 'auc': auc(labels, probs),
                   'precision': round(tp / max(1, tp + fp), 3), 'recall': round(tp / max(1, tp + fn), 3),
                   'windows': int(len(labels)), 'fall_windows': int(labels.sum())},
        'video': video_scores(rows, probs_by_video, rules, THRESHOLD),
        'folds': folds,
    }
    print(json.dumps(metrics, ensure_ascii=False, indent=1))

    x, y = arrays(rows)
    final = fit(x, y, device).cpu()
    OUT.mkdir(parents=True, exist_ok=True)
    torch.save({'state_dict': final.state_dict(),
                'config': {'fps': FPS, 'frames': FRAMES, 'features': FEATURES, 'width': 64, 'threshold': THRESHOLD,
                           'epochs': EPOCHS, 'seed': SEED, 'train_windows': int(len(y)), 'train_fall_windows': int(y.sum())}},
               OUT / 'fall_classifier.pt')
    (OUT / 'metrics.json').write_text(json.dumps(metrics, ensure_ascii=False, indent=1), encoding='utf-8')
    (OUT / 'cv_predictions.json').write_text(json.dumps(probs_by_video), encoding='utf-8')
    print('saved', OUT / 'fall_classifier.pt')


if __name__ == '__main__':
    main()
