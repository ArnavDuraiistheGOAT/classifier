"""Math core for the Active Focus Classifier.

STUBS ONLY: implement each function body yourself. ``main.py`` (non --mock mode)
calls these in this order and tells you which one raised NotImplementedError.
"""
from __future__ import annotations

import numpy as np


def compute_motion_energy(flow_vectors: np.ndarray, roi_mask: np.ndarray) -> float:
    """Average optical-flow magnitude inside the region of interest.

    Parameters
    ----------
    flow_vectors : np.ndarray
        Dense optical flow, shape ``(H, W, 2)``, dtype ``float32``. Channel 0 is
        horizontal displacement (dx) and channel 1 is vertical displacement (dy),
        in pixels, between two sampled frames.
    roi_mask : np.ndarray
        Boolean mask, shape ``(H, W)``; ``True`` marks pixels inside the ROI
        (by default the lower 50% of the frame, i.e. the desk).

    Returns
    -------
    float
        Scalar >= 0: mean motion magnitude over ROI pixels (pixels per sample
        interval). Must return 0.0 if the mask selects no pixels.
    """
    raise NotImplementedError("TODO: implement math")


def compute_head_pose_angle(
    nose: np.ndarray,
    left_shoulder: np.ndarray,
    right_shoulder: np.ndarray,
) -> float:
    """Head tilt / offset angle relative to the shoulder line.

    Parameters
    ----------
    nose, left_shoulder, right_shoulder : np.ndarray
        Each shape ``(3,)`` as ``(x, y, visibility)``. ``x`` and ``y`` are
        normalized to ``[0, 1]`` (origin top-left, y grows downward);
        ``visibility`` is in ``[0, 1]``.

    Returns
    -------
    float
        Signed angle in radians describing the head's offset/tilt. The exact
        definition (and sign convention) is yours to choose. ``main.py``
        takes ``abs()`` of this value when it builds the feature vector.
    """
    raise NotImplementedError("TODO: implement math")


def emission_probability(features: np.ndarray, weights: np.ndarray, bias: float) -> float:
    """Probability of being focused given the feature vector, P(focused | features).

    Parameters
    ----------
    features : np.ndarray
        Shape ``(D,)``. In the default pipeline ``D = 2`` and the order is
        ``[motion_energy, abs(head_pose_angle)]``.
    weights : np.ndarray
        Shape ``(D,)``, model weights.
    bias : float
        Scalar model bias.

    Returns
    -------
    float
        Probability strictly inside ``(0.0, 1.0)``.
    """
    raise NotImplementedError("TODO: implement math")


def hmm_forward_step(
    prev_belief: np.ndarray,
    transition_matrix: np.ndarray,
    emission_probs: np.ndarray,
) -> np.ndarray:
    """One forward-algorithm (filtering) update for the 2-state HMM.

    Parameters
    ----------
    prev_belief : np.ndarray
        Shape ``(2,)``: ``[P(Focused), P(Idle)]`` at the previous step; sums to 1.0.
    transition_matrix : np.ndarray
        Shape ``(2, 2)`` with ``T[i, j] = P(state_j at t | state_i at t-1)``.
        Each row sums to 1.0.
    emission_probs : np.ndarray
        Shape ``(2,)``: ``[P(x | Focused), P(x | Idle)]`` for the current
        observation ``x``.

    Returns
    -------
    np.ndarray
        Shape ``(2,)``: updated, normalized belief ``[P(Focused), P(Idle)]``
        summing to 1.0.
    """
    raise NotImplementedError("TODO: implement math")
