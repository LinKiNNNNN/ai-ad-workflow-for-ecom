"""Compare a replacement voice with the original, to protect lip-sync.

  compare_voice.py original.wav new.mp3

Shows the length, pitch, delay in each 4 s block, and any word that changed or moved.
A steady delay is fine: trim that much off the start. A delay that varies means lips will drift.
"""
import difflib, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import media


def main():
    sys.stdout.reconfigure(encoding="utf8")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    A, B = (media.pcm(p) for p in sys.argv[1:])
    print(f"length {len(A) / media.SR:.2f} -> {len(B) / media.SR:.2f} s, pitch {media.pitch(A)} -> {media.pitch(B)} Hz")
    env = lambda a: np.sqrt((a[:len(a) // 160 * 160].reshape(-1, 160) ** 2).mean(1))
    ea, eb = env(A), np.r_[np.zeros(40), env(B), np.zeros(440)]
    lags = []
    for t in range(0, max(len(ea) - 100, 1), 400):
        x = ea[t:t + 400]
        if x.max() < .01 or len(x) < 100:
            continue
        y = eb[t:t + len(x) + 80]
        c = np.correlate(y - y.mean(), x - x.mean(), "valid")
        lags.append((int(c.argmax()) - 40) * 10)
    med = int(np.median(lags)) if lags else 0
    print(f"delay by block (ms): {lags}\ntypical delay {med} ms, spread {max(lags) - min(lags) if lags else 0} ms")
    W, V = media.transcribe(A), media.transcribe(B)
    a, b = [media.norm(w[0]) for w in W], [media.norm(w[0]) for w in V]
    moved = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            moved += [(W[i + n][0], round(W[i + n][1], 2), round(V[k + n][1] - W[i + n][1] - med / 1000, 2)) for n in range(j - i)]
        else:
            print(f"changed: '{' '.join(x[0] for x in W[i:j])}' -> '{' '.join(x[0] for x in V[k:l])}'")
    off = [m for m in moved if abs(m[2]) > .15]
    print(f"{len(moved)} of {len(W)} words match. Moved more than 0.15 s: {off or 'none'}")


if __name__ == "__main__":
    main()
