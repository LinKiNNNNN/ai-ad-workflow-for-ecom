"""Put the real product into a still at its true size. Free, and the label is never redrawn.

Picture models draw small products too big, and stretch them when asked to repair around them.
So make the still with an EMPTY hand, then lay the product on top with this tool.

  place_product.py empty-hand.jpg out.jpg --product photo.jpg --box x0,y0,x1,y1 --cm 8
                   --guide x1,y1,x2,y2=CM --at X,Y [--angle 5] [--round 13] [--shadow 0.35] [--front mask.png]

  --box    the product in its photo, standing upright (skip it if the photo is a cut-out PNG)
  --cm     real height of the product
  --guide  a line on the still whose real length you know, best on the holding hand
           (an adult woman's four fingers side by side are about 7 to 7.5 cm across)
  --at     where the middle of the product's base goes, in pixels of the still
  --front  white where fingers must stay in front of the product
Prints the size used. Look at the result at full size before animating it.
"""
import argparse
import cv2
import numpy as np


def cutout(path, box, r):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im is None:
        raise SystemExit(f"Can't open {path}")
    if im.shape[2] == 4 and not box:
        ys, xs = np.where(im[..., 3] > 8)
        im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        return im[..., :3].astype(np.float32), im[..., 3].astype(np.float32) / 255
    if not box:
        raise SystemExit("Give --box, or a cut-out PNG with a clear background.")
    x0, y0, x1, y1 = box
    p = im[y0:y1, x0:x1, :3]
    h, w = p.shape[:2]
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (0, r), (w - 1, h - 1 - r), 255, -1)
    cv2.ellipse(m, (w // 2, r), (w // 2, r), 0, 180, 360, 255, -1)
    cv2.ellipse(m, (w // 2, h - 1 - r), (w // 2, r), 0, 0, 180, 255, -1)
    m = cv2.erode(cv2.copyMakeBorder(m, 1, 1, 1, 1, cv2.BORDER_CONSTANT), np.ones((3, 3), np.uint8))[1:-1, 1:-1]
    return p.astype(np.float32), m.astype(np.float32) / 255


def main():
    nums = lambda s: [int(float(v)) for v in s.split(",")]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("still"); ap.add_argument("out")
    ap.add_argument("--product", required=True); ap.add_argument("--box", type=nums)
    ap.add_argument("--cm", type=float, required=True); ap.add_argument("--guide", required=True)
    ap.add_argument("--at", type=nums, required=True); ap.add_argument("--angle", type=float, default=0)
    ap.add_argument("--round", type=int, default=13); ap.add_argument("--shadow", type=float, default=.35)
    ap.add_argument("--front")
    a = ap.parse_args()
    T = cv2.imread(a.still)
    if T is None:
        raise SystemExit(f"Can't open {a.still}")
    line, cm = a.guide.split("=")
    x1, y1, x2, y2 = map(float, line.split(","))
    ppc = np.hypot(x2 - x1, y2 - y1) / float(cm)
    P, M = cutout(a.product, a.box, a.round)
    k = a.cm * ppc / P.shape[0]
    if k > 1:
        print("LOOK: the product photo is smaller than needed, so it will be soft. Use a bigger one.")
    H, W = T.shape[:2]
    # shrink first for a clean result, then rotate about the base
    size = (max(1, round(P.shape[1] * k)), max(1, round(P.shape[0] * k)))
    P = cv2.resize(P, size, interpolation=cv2.INTER_AREA); M = cv2.resize(M, size, interpolation=cv2.INTER_AREA)
    A = cv2.getRotationMatrix2D((size[0] / 2, size[1]), a.angle, 1)
    A[:, 2] += np.array(a.at, float) - [size[0] / 2, size[1]]
    Pw = cv2.warpAffine(P, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Mw = cv2.warpAffine(M, A, (W, H), flags=cv2.INTER_LINEAR)
    Mw = cv2.GaussianBlur(Mw, (0, 0), .8)
    front = np.zeros((H, W), np.float32)
    if a.front:
        front = cv2.GaussianBlur(cv2.imread(a.front, 0), (0, 0), 1.0).astype(np.float32) / 255
    d = size[0] * .06                       # soft contact shadow, down and to the right
    S = cv2.warpAffine(Mw, np.float32([[1, 0, d], [0, 1, d]]), (W, H))
    S = cv2.GaussianBlur(S, (0, 0), d) * a.shadow * (1 - front)
    o = T.astype(np.float32) * (1 - S[..., None])
    Mw = (Mw * (1 - front))[..., None]
    o = np.clip(o * (1 - Mw) + Pw * Mw, 0, 255).astype(np.uint8)
    cv2.imwrite(a.out, o, [cv2.IMWRITE_JPEG_QUALITY, 96])
    print(f"{ppc:.1f} px per cm. Product is {size[0]} x {size[1]} px, {a.cm:g} cm tall, {100 * size[1] / H:.0f}% of the picture height.")


if __name__ == "__main__":
    main()
