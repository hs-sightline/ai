"""Turn a short history of MediaPipe poses into the classifier input.

Shared by training (fall/train.py) and inference (fall/infer.py) so both see the same numbers.
A window is FRAMES poses sampled at FPS (1.5 s). Joints are moved so the first visible hip
centre is the origin and divided by the window's median torso length, which keeps the
downward motion of a fall but removes camera distance.
"""
import numpy as np

FPS = 10
FRAMES = 15
JOINTS = 33
# MediaPipe left/right joint pairs, swapped for the horizontal-flip augmentation.
MIRROR = [0, 4, 5, 6, 1, 2, 3, 8, 7, 10, 9, 12, 11, 14, 13, 16, 15, 18, 17, 20, 19, 22, 21,
          24, 23, 26, 25, 28, 27, 30, 29, 32, 31]
# per joint x, y, visibility + angle/90, upright, horizontal, present
FEATURES = JOINTS * 3 + 4


def frame_array(pose):
    """(33, 3) joints in image-normalised x, y and visibility; None when no pose."""
    if pose is None:
        return None
    return np.asarray(pose['landmarks'], dtype=np.float32)


def window_features(poses):
    """poses: list of FRAMES pose dicts (or None). Returns (FRAMES, FEATURES) float32."""
    out = np.zeros((len(poses), FEATURES), dtype=np.float32)
    joints = [frame_array(p) for p in poses]
    present = [j for j in joints if j is not None]
    if not present:
        return out
    torso = [np.linalg.norm((j[11, :2] + j[12, :2]) / 2 - (j[23, :2] + j[24, :2]) / 2) for j in present]
    scale = max(float(np.median(torso)), 1e-3)
    origin = (present[0][23, :2] + present[0][24, :2]) / 2
    for index, (pose, j) in enumerate(zip(poses, joints)):
        if j is None:
            continue
        xy = (j[:, :2] - origin) / scale
        out[index, :JOINTS * 3] = np.concatenate([xy, j[:, 2:3]], axis=1).reshape(-1)
        f = pose['features']
        out[index, JOINTS * 3:] = [f['angle'] / 90, float(f['upright']), float(f['horizontal']), 1.0]
    return out


def mirror(window):
    """Left/right flip of a (FRAMES, FEATURES) window."""
    flipped = window.copy()
    joints = flipped[:, :JOINTS * 3].reshape(len(window), JOINTS, 3)[:, MIRROR].copy()
    joints[:, :, 0] *= -1
    flipped[:, :JOINTS * 3] = joints.reshape(len(window), -1)
    return flipped


def primary_pose(poses):
    """The largest body in the frame; GMDCSA24 videos show one actor."""
    if not poses:
        return None
    return max(poses, key=lambda p: (p['box'][2] - p['box'][0]) * (p['box'][3] - p['box'][1]))
