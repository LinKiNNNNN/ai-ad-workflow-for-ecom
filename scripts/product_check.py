"""Check that a product keeps its size, shape and label. Needs opencv-python.

  product_check.py clip.mp4 --label real.jpg --box x0 y0 x1 y1 [--every 0.25] [--sheet sheet.jpg]
      Finds the real label in frames across the clip and reports size change, shape change and label match.
      real.jpg is the approved start picture (best, above all when the label is small) or a sharp front photo of the
      product, and the box is its label in that picture's pixels.

  product_check.py still.jpg --product x1,y1,x2,y2 --cm 8 --guide x1,y1,x2,y2=8.5
      Works out how tall the product looks in real centimetres. --product is a line from its bottom to its top,
      --guide a line on something of known size at the SAME distance from the lens, such as the holding hand.

It flags frames to look at. It cannot judge fingers, light or the balm: open the sheet as well.
"""
import argparse, math, sys
from pathlib import Path
import cv2
import numpy as np

SIZE, SHAPE, LABEL = .12, .08, .55  # look closer past these: size change, width-to-height change, label match


def line(s):
    v = [float(x) for x in s.split(",")]
    if len(v) != 4:
        sys.exit("Give a line as x1,y1,x2,y2")
    return math.dist(v[:2], v[2:])


def true_size(a):
    if not a.cm or not a.guide or "=" not in a.guide:
        sys.exit("--product also needs --cm and --guide x1,y1,x2,y2=CM")
    g, cm = a.guide.rsplit("=", 1)
    looks = line(a.product) / line(g) * float(cm)
    off = looks / a.cm - 1
    print(f"Looks {looks:.1f} cm tall, really {a.cm:g} cm: {abs(off):.0%} too {'big' if off > 0 else 'small'}")
    if abs(off) <= .1:
        print("OK, within 10%")
        return 0
    print(f"FIX the still before paying for a clip: scale the product to {100 / (1 + off):.0f}% of its current size")
    return 1


def finder(path, box):
    im = cv2.imread(path)
    if im is None:
        sys.exit(f"Cannot open {path}")
    x0, y0, x1, y1 = box
    r = im[y0:y1, x0:x1]
    if not r.size:
        sys.exit("--box is outside the label photo")
    k = min(1, 700 / r.shape[1])
    r = cv2.cvtColor(cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    sift = cv2.SIFT_create(4000, contrastThreshold=.01)
    kr, dr = sift.detectAndCompute(r, None)
    h, w = r.shape
    corners = np.float32([[0, 0], [w, 0], [w, h], [0, h]]).reshape(-1, 1, 2)

    def find(frame):
        s = max(1, 1600 / max(frame.shape[:2]))
        g = cv2.cvtColor(cv2.resize(frame, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY)
        kf, df = sift.detectAndCompute(g, None)
        if df is None or len(kf) < 8:
            return None
        m = [p[0] for p in cv2.BFMatcher().knnMatch(dr, df, k=2) if len(p) == 2 and p[0].distance < .75 * p[1].distance]
        if len(m) < 10:
            return None
        P, Q = np.float32([kr[i.queryIdx].pt for i in m]), np.float32([kf[i.trainIdx].pt for i in m])
        A, ok = cv2.estimateAffine2D(P, Q, method=cv2.RANSAC, ransacReprojThreshold=5)
        if A is None or ok.sum() < 10:
            return None
        q = cv2.transform(corners, A).reshape(-1, 2)
        tall = (math.dist(q[0], q[3]) + math.dist(q[1], q[2])) / 2
        wide = (math.dist(q[0], q[1]) + math.dist(q[3], q[2])) / 2
        if tall < 20 or wide < 20 or not .4 < (wide / tall) / (w / h) < 1.6:
            return None
        flat = cv2.warpAffine(g, A, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        z = (max(24, min(w, round(wide / s))), max(24, min(h, round(tall / s))))  # compare both at the size the label really has in the clip
        same = lambda i: cv2.GaussianBlur(cv2.resize(i, z, interpolation=cv2.INTER_AREA), (0, 0), 1).astype(np.float32)
        match = float(cv2.matchTemplate(same(flat), same(r), cv2.TM_CCOEFF_NORMED)[0, 0])
        return dict(tall=tall / s, shape=(wide / tall) / (w / h), match=match, quad=q / s, points=int(ok.sum()))
    return find


def frames(path, every):
    if Path(path).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
        im = cv2.imread(path)
        if im is None:
            sys.exit(f"Cannot open {path}")
        yield 0.0, im
        return
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        sys.exit(f"Cannot open {path}")
    fps, i, due = cap.get(cv2.CAP_PROP_FPS) or 24, 0, 0.0
    while True:
        if not cap.grab():
            break
        if i / fps >= due - 1e-6:
            ok, f = cap.retrieve()
            if not ok:
                break
            yield i / fps, f
            due += every
        i += 1


def clip(a):
    if not a.label or not a.box:
        sys.exit("Checking a clip needs --label and --box")
    find, rows, tiles = finder(a.label, a.box), [], []
    for t, f in frames(a.media, a.every):
        r = find(f)
        rows.append((t, r))
        if a.sheet:
            v = f.copy()
            if r:
                cv2.polylines(v, [r["quad"].astype(np.int32)], True, (0, 200, 0), max(2, v.shape[1] // 300))
            v = cv2.resize(v, (300, int(300 * v.shape[0] / v.shape[1])))
            cv2.putText(v, f"{t:.2f}s", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 2)
            tiles.append(v)
    if a.sheet and tiles:
        n = min(6, len(tiles))
        tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % n)
        cv2.imwrite(a.sheet, np.vstack([np.hstack(tiles[i:i + n]) for i in range(0, len(tiles), n)]))
    seen = [(t, r) for t, r in rows if r]
    print(f"{Path(a.media).name}: label found in {len(seen)} of {len(rows)} frames checked")
    if not seen:
        print("LOOK label never found. It may be small, turned away, covered or redrawn. Check the frames by eye.")
        return 1
    base, shape0, bad = seen[0][1]["tall"], seen[0][1]["shape"], 0
    print("  time   size  shape  label")
    for t, r in rows:
        if not r:
            print(f"{t:6.2f}   not found")
            continue
        size, shape = r["tall"] / base, r["shape"] / shape0
        why = [n for n, x in (("size", abs(size - 1) > SIZE), ("shape or turn", abs(shape - 1) > SHAPE), ("label", r["match"] < LABEL)) if x]
        bad += bool(why)
        print(f"{t:6.2f}  {size:5.0%}  {shape:5.0%}  {r['match']:5.2f}" + ("   LOOK " + ", ".join(why) if why else ""))
    print("Size is against the first frame found. Moving toward the lens also makes it bigger: compare it with the hand.")
    if bad or len(seen) < len(rows):
        print(f"LOOK {bad} flagged, {len(rows) - len(seen)} not found. Open the sheet at those times.")
        return 1
    print("OK size, shape and label held")
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("media"); p.add_argument("--label"); p.add_argument("--box", nargs=4, type=int)
    p.add_argument("--every", type=float, default=.25); p.add_argument("--sheet")
    p.add_argument("--product"); p.add_argument("--cm", type=float); p.add_argument("--guide")
    a = p.parse_args()
    if a.every <= 0:
        p.error("--every must be above 0")
    sys.exit(true_size(a) if a.product else clip(a))


if __name__ == "__main__":
    main()