"""Keep the approved picture's sharp label on the product while a clip moves.
labellock.py clip.mp4 picture.jpg out.mp4 "x,y x,y x,y ..." [sheet.jpg] [edge] [last] [paste] [round]
The polygon is the visible label in the picture, in 720x1280 coordinates, without fingers. Output 1080x1920.
  edge   x1,y1,x2,y2: something still, like a pocket lip, that hides everything below it (- for none)
  last   stop after this second        paste  leave the clip alone after this second
  round  the word "round", anywhere after the corners, for a tube, stick or bottle: give 4 corners (top left, top right,
         bottom right, bottom left) at the body's two sides, and the label wraps and turns with it. Leave out for boxes and pouches.
The label may move, tilt, change size a little and turn. It can't stretch or squeeze: a real label doesn't."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
ROUND = "round" in sys.argv[5:]; argv = [a for i, a in enumerate(sys.argv) if i < 5 or a != "round"]
clip, pic, out, poly = argv[1:5]; arg = lambda i: argv[i] if len(argv) > i and argv[i] not in ("", "-") else None
sheet = arg(5); edge = [float(v) for v in arg(6).split(",")] if arg(6) else None
LAST = float(arg(7) or 1e9); PASTE = float(arg(8) or 1e9)
W, H, K = 1080, 1920, 1.5
P = np.array([[float(v) for v in p.split(",")] for p in poly.split()]) * K
ref = cv2.resize(cv2.imread(pic), (W, H), interpolation=cv2.INTER_AREA)
x0, y0 = np.maximum((P.min(0) - 70).astype(int), 0); x1, y1 = np.minimum((P.max(0) + 70).astype(int), (W, H))
R = ref[y0:y1, x0:x1]; h, w = R.shape[:2]; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [(P - (x0, y0)).astype(np.int32)], 255)
soft = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
alpha = soft(cv2.erode(m, np.ones((5, 5), np.uint8)), 2.0).astype(np.float32) / 255; full = soft(m, 1.0).astype(np.float32) / 255
G = 220; X0, Y0 = max(x0 - G, 0), max(y0 - G, 0); X1, Y1 = min(x1 + G, W), min(y1 + G, H); bw, bh = X1 - X0, Y1 - Y0
up = lambda f: cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4)
c0 = (P.mean(0) - (x0, y0)).astype(np.float64); off = np.array([x0 - X0, y0 - Y0], float)


def view(win):  # what is compared: edges and shapes in color, plus a little plain brightness to stay on the product
    a = soft(win, 2.0).astype(np.float32); low = soft(cv2.cvtColor(win, cv2.COLOR_BGR2GRAY), 6).astype(np.float32)
    return np.dstack([a - soft(a, 12), low * .25])


def matrix(p):  # picture crop -> search window. p = shift x, shift y, tilt, size, turn
    dx, dy, t, s, u = p; c, n = np.cos(t), np.sin(t); A = np.exp(s) * np.array([[c, -n], [n, c]]) @ np.diag([1 if ROUND else np.exp(u), 1])
    return np.float32(np.column_stack([A, c0 + off + (dx, dy) - A @ c0]))


if ROUND:  # the body's middle line and half width, from the 4 corners
    Pc = P - (x0, y0); top, low = (Pc[0] + Pc[1]) / 2, (Pc[3] + Pc[2]) / 2; lean = (low[0] - top[0]) / (low[1] - top[1])
    RAD = (np.linalg.norm(Pc[1] - Pc[0]) + np.linalg.norm(Pc[2] - Pc[3])) / 4 * 1.01
def turn(x, y, u):  # where a point of a round body goes when it turns by u; False = out of sight
    mid = top[0] + lean * (y - top[1]); ang = np.arcsin(np.clip((x - mid) / RAD, -1, 1)) + u
    return mid + RAD * np.sin(np.clip(ang, -1.57, 1.57)), (abs(ang) < 1.35) & (abs(x - mid) < RAD)


# the label plus a rim around it, so its own borders hold it in place
ys, xs = np.nonzero(cv2.dilate(m, np.ones((13, 13), np.uint8))); pick = (ys % 3 == 0) & (xs % 3 == 0); ys, xs = ys[pick].astype(np.float32), xs[pick].astype(np.float32)
n4 = len(ys) // 4 * 4; ys, xs = ys[:n4], xs[:n4]
rim = abs(xs - (top[0] + lean * (ys - top[1]))) >= RAD * .985 if ROUND else None  # the sides stay where they are
def pixels(img, p):
    x, see = turn(xs, ys, p[4]) if ROUND else (xs, np.ones(n4, bool)); A = matrix(p)
    if ROUND: x = np.where(rim, xs, x); see = see | rim
    mx, my = A[0, 0] * x + A[0, 1] * ys + A[0, 2], A[1, 0] * x + A[1, 1] * ys + A[1, 2]
    return cv2.remap(img, np.float32(mx).reshape(4, -1), np.float32(my).reshape(4, -1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).reshape(-1, 4), see
def gap(z, key):  # difference after evening out light and contrast; its square sum is 2 - 2 x match
    see = (z[1] & key[1])[:, None].astype(np.float32); n = see.sum() + 1e-6; a, b = z[0] * see, key[0] * see
    a = a - see * (a.sum(0) / n); b = b - see * (b.sum(0) / n)
    return (a / (np.sqrt((a * a).sum()) + 1e-6) - b / (np.sqrt((b * b).sum()) + 1e-6)).ravel()
match = lambda z, key: 1 - float((gap(z, key) ** 2).sum()) / 2


UNIT = np.array([3, 3, .03, .015, .06 if ROUND else .015]); HOLD = np.array([0, 0, 0, 2e-4, 2e-4 if ROUND else 2e-3])  # step sizes; a small pull back to no size change and no turn
TOP = np.array([1e9, 1e9, 1.2, .18, .7 if ROUND else .05])
def fit(img, key, start, rounds=14):  # works the move out from how the pixels change, instead of trying positions one by one
    q = np.clip(start, -TOP, TOP) / UNIT; lam = 1e-2; r = gap(pixels(img, q * UNIT), key)
    def cost(r, q, wt): return float((wt * r * r).sum() + (HOLD * q * q).sum())
    for _ in range(rounds):
        a = np.abs(r); lim = 2.5 * np.median(a) + 1e-9; wt = np.minimum(1, lim / np.maximum(a, 1e-12))  # scrambled print counts less
        J = np.stack([(gap(pixels(img, (q + e) * UNIT), key) - r) / .2 for e in np.eye(5) * .2]); A = (J * wt) @ J.T + np.diag(HOLD); g = (J * wt) @ r + HOLD * q; c = cost(r, q, wt); moved = 0
        for _ in range(4):
            d = np.clip(-np.linalg.solve(A + lam * np.diag(np.diag(A) + 1e-9), g), -4, 4); q2 = np.clip((q + d) * UNIT, -TOP, TOP) / UNIT; r2 = gap(pixels(img, q2 * UNIT), key)
            if cost(r2, q2, wt) < c: moved = np.abs(q2 - q).max(); q, r = q2, r2; lam = max(lam / 5, 1e-5); break
            lam *= 6
        if moved < .01: break
    return q * UNIT, 1 - float((r ** 2).sum()) / 2


gy, gx = np.mgrid[0:bh, 0:bw].astype(np.float32)
def lay(p):  # the picture's label and its mask, drawn in the search window
    I = cv2.invertAffineTransform(matrix(p)); x, y = I[0, 0] * gx + I[0, 1] * gy + I[0, 2], I[1, 0] * gx + I[1, 1] * gy + I[1, 2]
    sx, see = turn(x, y, -p[4]) if ROUND else (x, np.ones_like(x, bool)); go = lambda im, mx, **k: cv2.remap(im, np.float32(mx), np.float32(y), **k)
    a = go(alpha, sx, interpolation=cv2.INTER_LINEAR)
    if ROUND: a = np.minimum(go(full, sx, interpolation=cv2.INTER_LINEAR) * soft(see.astype(np.float32), 1), go(full, x, interpolation=cv2.INTER_LINEAR))  # never past the body's sides
    return go(R, sx, interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32), a[..., None]


cap = cv2.VideoCapture(clip); fps = cap.get(5); raw = []
while True:
    good, f = cap.read()
    if not good or len(raw) / fps > LAST: break
    raw.append(f)
# --- follow the label
first = view(up(raw[0])[Y0:Y1, X0:X1]); p0, c = fit(first, pixels(view(ref[Y0:Y1, X0:X1]), np.zeros(5)), np.zeros(5), 25)
key = pixels(first, p0)  # later frames are matched with the clip's own first frame, drawn in the same way
Q, cc, vel = [p0], [c], np.zeros(5); wins = ThreadPoolExecutor(4)
for v in wins.map(lambda f: view(up(f)[Y0:Y1, X0:X1]), raw[1:]):
    a, ca = max((fit(v, key, s) for s in (Q[-1] + vel, Q[-1])), key=lambda z: z[1])
    if ca < .9:  # not sure: start again from other tilts and turns around the last place
        tries = []
        for t in (-.2, 0, .2):
            for u in ((-.5, -.25, 0, .25, .5) if ROUND else (0,)):
                s = Q[-1] + (0, 0, t, 0, 0); s[4] = u; tries.append((match(pixels(v, s), key), tuple(s)))
        a, ca = max([(a, ca)] + [fit(v, key, np.array(s)) for _, s in sorted(tries, reverse=True)[:4]], key=lambda z: z[1])
    vel = np.clip(a - Q[-1], -10 * UNIT, 10 * UNIT) * .8; vel[3:] = 0; Q.append(a); cc.append(ca)
Q = np.array(Q)
if ROUND: u = np.pad(Q[:, 4], 3, "edge"); u = np.pad(np.median(np.stack([u[i:i + len(Q)] for i in range(7)]), 0), 4, "edge"); Q[:, 4] = np.mean([u[i:i + len(Q)] for i in range(9)], 0)  # a turn is slow, so single jumps are misreadings
k = np.array([1, 2, 3, 2, 1]) / 9; pad = np.pad(Q, ((2, 2), (0, 0)), "edge"); Q = sum(k[i] * pad[i:i + len(Q)] for i in range(5))
if os.environ.get("LABELLOCK_LOG"): np.save(os.environ["LABELLOCK_LOG"], Q)
ok = np.convolve(np.pad((np.array(cc) > .35).astype(float), 1, "edge"), np.ones(3) / 3, "valid")
ok = ok * np.clip((PASTE * fps - np.arange(len(ok))) / 4, 0, 1)  # fades out over 4 frames
edge_mask = np.ones((bh, bw, 1), np.float32)
if edge:
    ex0, ey0, ex1, ey1 = [v * K for v in edge]; edge_mask = np.clip((ey0 + (gx + X0 - ex0) * (ey1 - ey0) / (ex1 - ex0) - gy - Y0) / 3, 0, 1).astype(np.float32)[..., None]


def draw(i):
    big = up(raw[i]); q = big[Y0:Y1, X0:X1].astype(np.float32); wr, a = lay(Q[i]); a = a * edge_mask * np.float32(ok[i])
    n = soft(a[..., 0], 14)[..., None] + 1e-3; fix = np.clip((soft(q * a, 14).reshape(bh, bw, 3) - soft(wr * a, 14).reshape(bh, bw, 3)) / n, -40, 40)
    big[Y0:Y1, X0:X1] = np.clip(q * (1 - a) + (wr + fix) * a, 0, 255).astype(np.uint8); return big, q.astype(np.uint8)


enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", clip, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", out], stdin=subprocess.PIPE)
keep = []
for s in range(0, len(raw), 8):  # a few at a time, so memory stays low
    for i, (big, q) in enumerate(wins.map(draw, range(s, min(s + 8, len(raw)))), s):
        enc.stdin.write(big.tobytes())
        if i % max(1, len(raw) // 7) == 0: keep.append(np.vstack([q, big[Y0:Y1, X0:X1]]))
enc.stdin.close(); enc.wait()
if sheet: cv2.imwrite(sheet, np.hstack(keep))
if ROUND: print("turn, degrees, every 8th frame:", " ".join(f"{np.degrees(q[4]):.0f}" for q in Q[::8]))
print("frames with a sure match:", " ".join(str(i) for i, c in enumerate(cc) if c <= .35) or "all", "(listed = not)")
print(f"{len(raw)} frames, match worst {min(cc):.3f} mean {np.mean(cc):.3f}, moves up to {abs(Q[:, :2] - Q[0, :2]).max():.0f} px, tilts {np.degrees(np.ptp(Q[:, 2])):.1f} deg, size {100 * np.exp(Q[:, 3].min()):.0f}-{100 * np.exp(Q[:, 3].max()):.0f}%, " + (f"turns {np.degrees(Q[:, 4].min()):.0f} to {np.degrees(Q[:, 4].max()):.0f} deg" if ROUND else f"width {100 * np.exp(Q[:, 4].min()):.0f}-{100 * np.exp(Q[:, 4].max()):.0f}%"))
