"""Compare the color of cutaways with the presenter's clip. Needs opencv-python.

  color_check.py host.mp4 cutaway1.mp4 cutaway2.jpg ...

Flags a cutaway that is much warmer or cooler, brighter or darker, or stronger in color than the presenter.
Correct the cutaway, never the presenter's face. A scene that is meant to look different can be left alone.
Limits follow the b-roll check in github.com/kurbaitaev/ghost-editor (MIT); the code is our own.
"""
import sys
import cv2
import numpy as np

WARM, LIGHT, LOW, HIGH = 8, 15, .5, 2.0


def look(path):
    ims = []
    if path.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        ims = [cv2.imread(path)]
    else:
        cap = cv2.VideoCapture(path)
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        for i in np.linspace(0, max(n - 2, 0), 6).astype(int):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(i))
            ok, f = cap.read()
            if ok:
                ims.append(f)
    if not ims or ims[0] is None:
        sys.exit(f"Cannot open {path}")
    lab = np.concatenate([cv2.cvtColor(cv2.resize(i, (180, 320)).astype(np.float32) / 255, cv2.COLOR_BGR2LAB).reshape(-1, 3) for i in ims])
    return np.median(lab[:, 0]), lab[:, 2].mean(), np.hypot(lab[:, 1], lab[:, 2]).mean()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    if len(sys.argv) < 3 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if "--help" in sys.argv or "-h" in sys.argv else 2
    L, b, c = look(sys.argv[1])
    bad = 0
    for p in sys.argv[2:]:
        l2, b2, c2 = look(p)
        sat = c2 / max(c, 1)
        why = []
        if abs(b2 - b) > WARM:
            why.append("too warm" if b2 > b else "too cool")
        if abs(l2 - L) > LIGHT:
            why.append("too bright" if l2 > L else "too dark")
        if not LOW <= sat <= HIGH:
            why.append("color too strong" if sat > HIGH else "color too weak")
        bad += bool(why)
        print(f"{'LOOK' if why else 'OK  '} {p}: warmth {b2 - b:+.0f}, light {l2 - L:+.0f}, color {sat:.1f}x" + (f"  <- {', '.join(why)}" if why else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
