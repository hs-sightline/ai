"""Fast checks for fall/: label parsing, window features and the model shape (no dataset needed)."""
import numpy as np
import pytest

from fall.features import FEATURES, FRAMES, mirror, window_features
from fall.gmdcsa24 import falling_intervals, read_labels

torch = pytest.importorskip('torch')


def pose(hip_y, horizontal=False):
    joints = [[0.5, 0.3, 0.9] for _ in range(33)]
    joints[11] = [0.45, hip_y - 0.2, 0.9]; joints[12] = [0.55, hip_y - 0.2, 0.9]
    joints[23] = [0.46, hip_y, 0.9]; joints[24] = [0.54, hip_y, 0.9]
    return {'box': [0.4, 0.1, 0.6, 0.9], 'landmarks': joints,
            'features': {'angle': 80 if horizontal else 5, 'upright': not horizontal, 'horizontal': horizontal}}


def test_falling_intervals_handle_dataset_typos():
    assert falling_intervals('05.mp4,05, Day, x, Falling (SW)[1.8 to 5]:; Walking[0 to 1.8]') == [(1.8, 5.0)]
    assert falling_intervals('01.mp4,03,Day,x,falling forward, Fall[0 to 3]') == [(0.0, 3.0)]
    assert falling_intervals('01.mp4,08, Day, x, Sitting[0 to 1]; Sleeping[2 to 8]') == []


def test_adl_rows_never_have_falls():
    rows = read_labels(1, 'ADL', 'File Name,x\n01.mp4,08, Day, x, Sitting[0 to 1]; Falling[2 to 8]\n')
    assert rows['01.mp4']['falls'] == [] and rows['01.mp4']['id'] == 'S1_ADL_01'


def test_window_features_keep_downward_motion_and_mask_missing_frames():
    poses = [pose(0.5 + 0.02 * i) for i in range(FRAMES - 1)] + [None]
    x = window_features(poses)
    assert x.shape == (FRAMES, FEATURES)
    hip_y = x[:, 23 * 3 + 1]
    assert hip_y[0] == pytest.approx(0, abs=1e-6) and hip_y[FRAMES - 2] > hip_y[0]
    assert x[-1].sum() == 0 and x[0, -1] == 1


def test_mirror_twice_is_identity():
    x = window_features([pose(0.5)] * FRAMES)
    assert np.allclose(mirror(mirror(x)), x)


def test_model_outputs_one_logit_per_window():
    from fall.train import FallNet
    out = FallNet()(torch.zeros(4, FRAMES, FEATURES))
    assert out.shape == (4,)


def test_windows_pad_short_videos():
    from fall.train import windows
    row = {'falls': [(0.0, 2.0)]}
    result = windows(row, [i / 10 for i in range(5)], [[pose(0.5)]] * 5)
    assert len(result) == 1 and result[0][0].shape == (FRAMES, FEATURES)


def test_shipped_model_loads_and_needs_a_sustained_high_probability():
    from fall.infer import MODEL, FallClassifier
    if not MODEL.is_file():
        pytest.skip('model not trained yet')
    clf = FallClassifier()
    probs = [clf.update([pose(0.5)], i / 10) for i in range(20)]
    assert probs[13] is None and 0 <= probs[-1] <= 1
    assert not clf.is_fall(0.99, 0.0) and not clf.is_fall(0.99, 0.5) and clf.is_fall(0.99, 0.8)
    assert not clf.is_fall(0.5, 0.9) and not clf.is_fall(0.99, 1.0)
