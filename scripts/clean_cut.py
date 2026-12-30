"""Cut a simple UGC video: whole takes, one steady frame, plain cuts, lips in time. No CapCut needed.

  clean_cut.py joins clip.mp4 [--from 1.2 --to 3.0]     find frames that can be dropped from a pause without a visible jump
  clean_cut.py build plan.json out.mp4                  make the cut and out.guide.wav, the clips' own speech on the new timeline
  clean_cut.py finish out.mp4 voice.mp3 final.mp4 [--room small|tiled|none] [--shift-ms N]
                                                        put the replacement voice on, with a light room echo
  clean_cut.py check final.mp4 out.mp4                  lip timing, pauses, frozen frames and color against the cut

plan.json: {"shots": [{"file": "a.mp4", "in": 0.0, "out": 5.2, "skip": [[38, 46]]}]}
"in" and "out" are seconds in the clip. "skip" is frame numbers of the clip, first and last one removed, from `joins`.

Order that kept the lips matched: build, send out.guide.wav through Voice Changer in one go, finish, check.
Everything stays at the clips' own frame rate, so nothing is repeated or resampled. Needs ffmpeg, numpy, scipy, opencv-python.
"""
import argparse, json, subprocess, sys
from pathlib import Path
import cv2
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import media

SR = 48000
ROOMS = {"small": (.30, -12, 6800, (6, 11, 18)), "tiled": (.48, -10, 7500, (5, 9, 14))}  # echo s, echo dB, mic top Hz, first reflections ms


def frames(path):
    c = cv2.VideoCapture(str(path))
    fps, out = c.get(cv2.CAP_PROP_FPS), []
    while True:
        ok, f = c.read()
        if not ok:
            break
        out.append(f)
    if not out:
        sys.exit(f"No picture in {path}")
    return fps, out


def small(f):
    g = cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (180, 320)), (0, 0), 1).astype(float)
    return g[15:200, 15:170]  # face and shoulders of a talking shot


def joins(a):
    fps, F = frames(a.clip)
    G, D = [small(f) for f in F], lambda i, j: float(np.abs(G[i] - G[j]).mean())
    lv = media.level(media.pcm(a.clip))
    quiet = np.convolve(lv, np.ones(5) / 5, "same") < np.percentile(lv, 95) - 25
    spans = [(a.start, a.end)] if a.end else []
    if not spans:
        i = 0
        while i < len(quiet):
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            if j - i > 45 and i > 5 and j < len(quiet) - 5:
                spans.append((i / 100, j / 100))
            i = max(j, i + 1)
    usual = float(np.median([D(i, i + 1) for i in range(len(G) - 1)]))
    print(f"{Path(a.clip).name}: {len(F)} frames at {fps:.0f} fps, usual change between frames {usual:.2f}")
    for s, e in spans:
        lo, hi = int(np.ceil((s + .08) * fps)), min(int((e - .08) * fps), len(G) - 1)
        c = [(j - i - 1, i, j) for i in range(lo, hi) for j in range(i + 3, hi + 1) if D(i, j) <= max(3.6, usual * 1.5)]
        c = [x for x in c if (e - s) - x[0] / fps >= .4]
        if c:
            n, i, j = max(c)
            print(f"  pause {s:.2f} to {e:.2f} s: \"skip\": [[{i + 1}, {j - 1}]] leaves {(e - s) - n / fps:.2f} s, difference {D(i, j):.2f}")
        else:
            print(f"  pause {s:.2f} to {e:.2f} s: no matching frames. Leave it, or cut at a line end")
    print("Look at the lips inside every pause too: a take can mouth words that are not in the sound.")


def build(a):
    plan = json.loads(Path(a.plan).read_text(encoding="utf8"))
    base, out = Path(a.plan).resolve().parent, Path(a.out)
    enc, snd, rate, total = None, [], None, 0
    for s in plan["shots"]:
        p = Path(s["file"]) if Path(s["file"]).is_absolute() else base / s["file"]
        fps, F = frames(p)
        if rate and abs(fps - rate) > .01:
            sys.exit(f"{p.name} is {fps:.2f} fps, the first clip is {rate:.2f}. Convert it first.")
        rate = rate or fps
        lo, hi = round(s.get("in", 0) * fps), min(len(F), round(s["out"] * fps)) if "out" in s else len(F)
        keep = [i for i in range(lo, hi) if not any(x <= i <= y for x, y in s.get("skip", []))]
        if not keep:
            sys.exit(f"Nothing left of {p.name}")
        if enc is None:
            enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", f"{fps}", "-i", "-", "-vf", "scale=out_color_matrix=bt709",
                                    "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(out) + ".v.mp4"], stdin=subprocess.PIPE)
        for i in keep:
            enc.stdin.write(cv2.resize(F[i], (1080, 1920), interpolation=cv2.INTER_CUBIC).tobytes())
        x, at = media.pcm(p, SR), lambda i: round(i * SR / fps)
        x = np.pad(x, (0, max(0, at(hi) - len(x))))
        runs = np.split(keep, np.where(np.diff(keep) > 1)[0] + 1)
        for r in runs:
            g, n = x[at(r[0]):at(r[-1] + 1)].astype(float).copy(), int(.006 * SR)
            g[:n] *= np.linspace(0, 1, n)
            g[-n:] *= np.linspace(1, 0, n)
            snd.append(g)
        print(f"  {total / rate:6.2f} s  {p.name}: {len(keep)} frames, {hi - lo - len(keep)} skipped")
        total += len(keep)
    enc.stdin.close()
    if enc.wait():
        sys.exit("ffmpeg could not write the picture")
    guide = out.with_suffix(".guide.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", str(guide)], input=np.concatenate(snd).astype(np.float32).tobytes(), check=True)
    mux(str(out) + ".v.mp4", guide, out)
    Path(str(out) + ".v.mp4").unlink()
    print(f"{out}: {total / rate:.2f} s\n{guide}: send this through Voice Changer")


def mux(video, sound, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(sound), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)


def envelope(x):
    return np.log(np.sqrt(np.convolve(x * x, np.ones(320) / 320, "same"))[::80] + 1e-3)


def lag(a, b, reach=60):
    """How many ms sound b is behind sound a (16 kHz)."""
    A, B = envelope(a), envelope(b)
    n = min(len(A), len(B))
    x, y = A[:n] - A[:n].mean(), B[:n] - B[:n].mean()
    return 5 * max(range(-reach, reach + 1), key=lambda k: float(np.dot(x[max(0, -k):n - max(0, k)], y[max(0, k):n - max(0, -k)])))


def room(x, kind):
    from scipy.signal import butter, fftconvolve, sosfilt
    rt, wet, lp, er = ROOMS[kind]
    rng, t = np.random.default_rng(1), np.arange(int(rt * 1.3 * SR)) / SR
    ir = rng.normal(0, 1, len(t)) * 10 ** (-3 * t / rt)
    ir[:int(er[0] / 1000 * SR)] = 0
    ir = sosfilt(butter(2, [220, 5200], "band", fs=SR, output="sos"), ir)
    ir /= np.sqrt((ir ** 2).sum())
    for k, ms in enumerate(er):
        ir[int(ms / 1000 * SR)] += (.55, -.42, .3)[k]
    w = fftconvolve(x, ir)[:len(x)]
    y = x + w * 10 ** (wet / 20) * np.sqrt((x ** 2).mean() / (w ** 2).mean())
    y = sosfilt(butter(3, lp, "low", fs=SR, output="sos"), sosfilt(butter(2, 130, "high", fs=SR, output="sos"), y))
    hiss = sosfilt(butter(1, [90, 2500], "band", fs=SR, output="sos"), rng.normal(0, 1, len(x)))
    return y / np.sqrt((y ** 2).mean()) * .1 + hiss / hiss.std() * 10 ** (-60 / 20)


def finish(a):
    cut, v = media.pcm(a.cut, SR).astype(float), media.pcm(a.voice, SR).astype(float)
    ms = a.shift_ms if a.shift_ms is not None else lag(media.pcm(a.cut), media.pcm(a.voice))
    n = round(ms / 1000 * SR)
    v = v[n:] if n >= 0 else np.pad(v, (-n, 0))
    v = np.pad(v, (0, max(0, len(cut) - len(v))))[:len(cut)]
    v = v if a.room == "none" else room(v, a.room)
    wav, raw = Path(a.out).with_suffix(".voice.wav"), v.astype(np.float32).tobytes()
    src = ["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *src, "-af", "ebur128", "-f", "null", "-"], input=raw, capture_output=True).stderr.decode(errors="ignore")
    L = float(e.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af", f"volume={-15 - L:.2f}dB,alimiter=limit=0.82:level=false,aresample={SR},pan=stereo|c0=c0|c1=c0", str(wav)], input=raw, check=True)
    mux(a.cut, wav, a.out)
    print(f"{a.out}: voice moved {ms} ms earlier, room {a.room}, about -15 LUFS. Now run check.")


def check(a):
    A, B = media.pcm(a.cut), media.pcm(a.final)
    n, bad = min(len(A), len(B)), []
    T = [lag(A[int(i * n / 4):int((i + 1) * n / 4)], B[int(i * n / 4):int((i + 1) * n / 4)]) for i in range(4)]
    print(f"voice against the clips' own speech, by quarter: {T} ms")
    if max(map(abs, T)) > 45:
        bad.append("the voice drifts from the lips")
    lv = media.level(B)
    q, i = np.convolve(lv, np.ones(5) / 5, "same") < np.percentile(lv, 95) - 25, 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]:
            j += 1
        if j - i > 70:
            print(f"  pause {i / 100:.2f} to {j / 100:.2f} s: look at the lips there")
        i = max(j, i + 1)
    (f1, X), (f2, Y) = frames(a.cut), frames(a.final)
    if abs(f1 - f2) > .01:
        bad.append(f"frame rate changed from {f1:.2f} to {f2:.2f}")
    G = [cv2.resize(y, (90, 160)).astype(float) for y in Y]
    still = [i for i in range(1, len(G)) if np.abs(G[i] - G[i - 1]).mean() < .02]
    if len(still) > 2:
        bad.append(f"{len(still)} repeated frames, first at {still[0] / f2:.2f} s")
    at = np.linspace(.05, .95, 9)
    c = np.array([[X[int(t * (len(X) - 1))].mean((0, 1)), Y[int(t * (len(Y) - 1))].mean((0, 1))] for t in at]).mean(0)
    d = (c[1] - c[0]) / c[0] * 100
    print(f"average blue, green, red: cut {c[0].round()}, final {c[1].round()}, change {d.round(1)} %")
    if np.abs(d).max() > 4:
        bad.append("the colors changed on export")
    print("LOOK: " + "; ".join(bad) if bad else "OK: timing, frames and color hold. Now ask the client to listen once.")
    return 1 if bad else 0


def main():
    sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    q = s.add_parser("joins"); q.add_argument("clip"); q.add_argument("--from", dest="start", type=float, default=0); q.add_argument("--to", dest="end", type=float); q.set_defaults(fn=joins)
    q = s.add_parser("build"); q.add_argument("plan"); q.add_argument("out"); q.set_defaults(fn=build)
    q = s.add_parser("finish"); q.add_argument("cut"); q.add_argument("voice"); q.add_argument("out"); q.add_argument("--room", choices=["none", *ROOMS], default="small"); q.add_argument("--shift-ms", type=int); q.set_defaults(fn=finish)
    q = s.add_parser("check"); q.add_argument("final"); q.add_argument("cut"); q.set_defaults(fn=check)
    a = p.parse_args()
    sys.exit(a.fn(a) or 0)


if __name__ == "__main__":
    main()
