"""Keep the approved picture's sharp label on the product while a clip moves.
labellock.py clip.mp4 picture.jpg out.mp4 "x,y x,y x,y ..." [sheet.jpg]
The polygon is the visible label in the picture, in 720x1280 coordinates, without fingers. Output 1080x1920."""
import subprocess, sys
import cv2, numpy as np
clip, pic, out, poly = sys.argv[1:5]; sheet = sys.argv[5] if len(sys.argv) > 5 else None
edge = [float(v) for v in sys.argv[6].split(",")] if len(sys.argv) > 6 else None  # x1,y1,x2,y2: something still, like a pocket lip, that hides everything below it
W, H, K = 1080, 1920, 1.5
P = np.array([[float(v) for v in p.split(",")] for p in poly.split()]) * K
ref = cv2.resize(cv2.imread(pic), (W, H), interpolation=cv2.INTER_AREA)
x0, y0 = (P.min(0) - 70).astype(int); x1, y1 = (P.max(0) + 70).astype(int); x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
R = ref[y0:y1, x0:x1]; m = np.zeros(R.shape[:2], np.uint8); cv2.fillPoly(m, [(P - (x0, y0)).astype(np.int32)], 255)
track = cv2.dilate(m, np.ones((25, 25), np.uint8)); alpha = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 2.0).astype(np.float32) / 255
soft = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
gR = soft(cv2.cvtColor(R, cv2.COLOR_BGR2GRAY), 2.5).astype(np.float32)
LAST = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9  # stop after this second
PASTE = float(sys.argv[8]) if len(sys.argv) > 8 else 1e9  # leave the clip alone after this second
cap = cv2.VideoCapture(clip); fps = cap.get(5); h, w = R.shape[:2]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", clip, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", out], stdin=subprocess.PIPE)
raw = []
while True:
    ok, f = cap.read()
    if not ok or len(raw) / fps > LAST: break
    raw.append(f)
G = 220; X0, Y0 = max(x0 - G, 0), max(y0 - G, 0); X1, Y1 = min(x1 + G, W), min(y1 + G, H)
M = np.float32([[1, 0, x0 - X0], [0, 1, y0 - Y0]]); Ms, cc = [], []
inside = cv2.erode(m, np.ones((7, 7), np.uint8)) > 0; tpl = gR[inside]; tpl = (tpl - tpl.mean()) / np.linalg.norm(tpl - tpl.mean())
for f in raw:
    big = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4); g = soft(cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)[Y0:Y1, X0:X1], 1.2).astype(np.float32)
    near = cv2.dilate(cv2.warpAffine(track, M, (X1 - X0, Y1 - Y0)), np.ones((31, 31), np.uint8)); best = (0, M)  # the mask follows the label
    guess = M.copy(); u8 = np.clip(g, 0, 255).astype(np.uint8)
    if len(Ms):  # follow the label's own points from the last frame, for fast moves
        pt = cv2.goodFeaturesToTrack(prev, 80, .01, 6, mask=cv2.erode(cv2.warpAffine(m, M, (X1 - X0, Y1 - Y0)), np.ones((9, 9), np.uint8)))
        if pt is not None:
            nx, st, _ = cv2.calcOpticalFlowPyrLK(prev, u8, pt, None, winSize=(41, 41), maxLevel=4); good = st.ravel() == 1
            if good.sum() > 5:
                A2, _ = cv2.estimateAffinePartial2D(pt[good], nx[good], ransacReprojThreshold=4)
                if A2 is not None: guess = (np.vstack([A2, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2]
    prev = u8
    near = near | cv2.dilate(cv2.warpAffine(track, guess.astype(np.float32), (X1 - X0, Y1 - Y0)), np.ones((9, 9), np.uint8))
    guess = np.float32(guess); best = (-1, guess)
    def score(q):
        z = cv2.warpAffine(g, q, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)[inside]; z = z - z.mean(); return float((z * tpl).sum() / (np.linalg.norm(z) + 1e-6))
    for step in (9, 3):  # look around the guess, then refine
        base = best[1] if best[0] > -1 else guess
        for m0 in ((base, M) if step == 9 else (base,)):
            for dy in range(-4, 5):
                for dx in range(-3, 4):
                    q = np.float32(m0).copy(); q[0, 2] += dx * step; q[1, 2] += dy * step; c = score(q)
                    if c > best[0]: best = (c, q)
    try:
        q = cv2.findTransformECC(gR, g, best[1].copy(), cv2.MOTION_AFFINE, (3, 60, 1e-5), cv2.dilate(cv2.warpAffine(track, best[1], (X1 - X0, Y1 - Y0)), np.ones((5, 5), np.uint8)), 5)[1]; c = score(q)
        if c > best[0] and abs(np.linalg.det(q[:, :2]) - np.linalg.det(np.float32(M)[:, :2])) < .06: best = (c, q)
    except cv2.error: pass
    c, M = best
    Ms.append(M.copy()); cc.append(c)
S = np.array(Ms); k = np.array([1, 2, 3, 2, 1]) / 9; pad = np.pad(S, ((2, 2), (0, 0), (0, 0)), "edge"); S = sum(k[i] * pad[i:i + len(S)] for i in range(5)).astype(np.float32)
keep = []; bh, bw = Y1 - Y0, X1 - X0; ok = np.convolve(np.pad((np.array(cc) > .5).astype(float), 1, 'edge'), np.ones(3) / 3, 'valid')
ok = ok * np.clip((PASTE * fps - np.arange(len(ok))) / 4, 0, 1)  # fades out over 4 frames
lip = np.ones((bh, bw, 1), np.float32)
if edge:
    ex0, ey0, ex1, ey1 = [v * K for v in edge]; xx, yy = np.meshgrid(np.arange(bw) + X0, np.arange(bh) + Y0); lip = np.clip((ey0 + (xx - ex0) * (ey1 - ey0) / (ex1 - ex0) - yy) / 3, 0, 1).astype(np.float32)[..., None]
for i, f in enumerate(raw):
    big = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4); q = big[Y0:Y1, X0:X1].astype(np.float32)
    wr = cv2.warpAffine(R, S[i], (bw, bh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); a = cv2.warpAffine(alpha, S[i], (bw, bh))[..., None] * lip * ok[i]
    n = soft(a[..., 0], 14)[..., None] + 1e-3; fix = np.clip((soft(q * a, 14).reshape(bh, bw, 3) - soft(wr * a, 14).reshape(bh, bw, 3)) / n, -40, 40)
    big[Y0:Y1, X0:X1] = np.clip(q * (1 - a) + (wr + fix) * a, 0, 255).astype(np.uint8); enc.stdin.write(big.tobytes())
    if i % max(1, len(raw) // 7) == 0: keep.append(np.vstack([q.astype(np.uint8), big[Y0:Y1, X0:X1]]))
enc.stdin.close(); enc.wait()
if sheet: cv2.imwrite(sheet, np.hstack(keep))
print("frames with a sure match:", " ".join(str(i) for i, c in enumerate(cc) if c <= .5) or "all", "(listed = not)")
print(f"{len(raw)} frames, match worst {min(cc):.3f} mean {np.mean(cc):.3f}, label moves up to {abs(S[:, :, 2] - S[0, :, 2]).max():.1f} px")
