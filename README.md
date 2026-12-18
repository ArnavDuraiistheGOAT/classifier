# Latent Active Focus Classifier (prototype)

On-device, privacy-first focus detection for a study timelapse app. Samples a
video once per second, extracts motion (optical flow) and posture (MediaPipe
Pose) features, and smooths a per-frame focus probability with a 2-state HMM.

## Quick start

```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py --mock
```

Run on a real video (after implementing `math_core.py`):

```bash
python main.py --video study.mp4 --output output_demo.mp4
```

## Files

| File | Purpose |
|------|---------|
| `config.py` | Constants: sampling interval, resize width, ROI, HMM matrix, dummy weights |
| `extractors.py` | Video sampling, Farneback optical flow, MediaPipe landmarks, desk ROI mask |
| `math_core.py` | **Your stubs**: motion energy, head pose, emission prob, HMM step |
| `visualize.py` | Blurred 2-panel demo renderer (MP4, GIF fallback) |
| `main.py` | CLI + `--mock` mode with placeholder math |

## Notes

- `mediapipe` is pinned to `<=0.10.21`: newer releases removed the legacy `mediapipe.solutions` API.
- The first run on a real video downloads MediaPipe's small pose model (needs internet once).
- `--mock` needs no video and no model download.

## Privacy

Raw frames are never written to disk or kept in a history. Demo output is
Gaussian-blurred before it is drawn.
