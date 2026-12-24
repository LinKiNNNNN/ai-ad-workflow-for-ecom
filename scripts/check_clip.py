"""Check a generated clip before accepting or retaking it.

  check_clip.py clip.mp4 --line "Exact script line" [--say "Brand=Phonetic"] [--sheet sheet.jpg]
  check_clip.py --manifest shots.json --sheets FOLDER      shots.json: [{"clip": "a.mp4", "line": "..."}]

Prints the words compared with the script, where to trim, pauses to shorten, speed and pitch, and saves a
sheet of frames to look at. It cannot judge the picture: open the sheet and use references/qa.md.
"""
import argparse, json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import media


def sheet(clip, out, dur, n=8):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    fps = n / max(dur, .1)
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(clip), "-vf", f"fps={fps:.4f},scale=360:-2,tile={(n + 1) // 2}x2", "-frames:v", "1", str(out)], capture_output=True, text=True)
    if r.returncode:
        print("   sheet failed:", r.stderr[:200])


def check(clip, line, say, out, size):
    dur, w, h = media.duration(clip)
    print(f"\n{Path(clip).name}: {dur:.2f} s, {w}x{h}")
    if out:
        sheet(clip, out, dur)
        print(f"   frames: {out}")
    if not line:
        return True
    a = media.pcm(clip)
    H = media.as_written(media.transcribe(a, size), say)
    if not H:
        print("   FAIL no speech heard")
        return False
    D = media.diff(line.split(), [x[0] for x in H])
    for op, x, y, k, l in D:
        at = f"{H[k][1]:.2f} s" if k < len(H) else "the end"
        if op == "insert":
            print(f"   EXTRA '{y}' at {at}")
        elif op == "delete":
            print(f"   MISSING '{x}' near {at}")
        else:
            print(f"   HEARD '{y}' instead of '{x}' at {at} (may be the recognizer; listen)")
    if not D:
        print("   words match the script")
    s, e = media.loud_edges(a, H[0][1], H[-1][2])
    s, e = max(0, s - .05), min(dur, e + .08)
    print(f"   keep {s:.2f} to {e:.2f} s, {len(H) / max(e - s, .1):.1f} words a second, voice pitch {media.pitch(a)} Hz")
    gaps = [(p[2], q[1]) for p, q in zip(H, H[1:]) if q[1] - p[2] > .25]
    if gaps:
        print("   pauses to shorten: " + ", ".join(f"{x:.2f} to {y:.2f}" for x, y in gaps))
    return not D


def main():
    sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("clip", nargs="?"); p.add_argument("--line"); p.add_argument("--say", action="append")
    p.add_argument("--sheet"); p.add_argument("--manifest"); p.add_argument("--sheets"); p.add_argument("--model", default="base.en")
    a = p.parse_args()
    if a.manifest:
        jobs = [(j["clip"], j.get("line"), str(Path(a.sheets) / (Path(j["clip"]).stem + ".jpg")) if a.sheets else None) for j in json.loads(Path(a.manifest).read_text(encoding="utf8"))]
    elif a.clip:
        jobs = [(a.clip, a.line, a.sheet)]
    else:
        p.error("give a clip or --manifest")
    ok = [check(c, l, a.say, o, a.model) for c, l, o in jobs]
    print(f"\n{sum(ok)} of {len(ok)} have the right words. Now look at the frames.")


if __name__ == "__main__":
    main()
