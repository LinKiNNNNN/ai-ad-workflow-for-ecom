"""Word-by-word caption timing from the finished voice, using the script's exact words.

  captions.py voice.wav captions.txt out.json [--say "Brand=Phonetic"] [--model base.en]

captions.txt holds the exact script split into on-screen groups with |, and * before a word to make its group big:
  *Stop! | Put the | lotion down.
"""
import argparse, difflib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import media


def main():
    sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("voice"); p.add_argument("text"); p.add_argument("out"); p.add_argument("--say", action="append", default=[])
    p.add_argument("--model", default="base.en")
    a = p.parse_args()
    groups = [g.split() for g in re.sub(r"\s+", " ", Path(a.text).read_text(encoding="utf8")).split("|") if g.strip()]
    W = [(gi, w.lstrip("*"), any(x.startswith("*") for x in g)) for gi, g in enumerate(groups) for w in g]
    key = [media.norm(w[1]) for w in W]
    snd = media.pcm(a.voice)
    H = media.as_written(media.transcribe(snd, a.model), a.say)
    T = [None] * len(W)
    for op, i, j, k, l in difflib.SequenceMatcher(None, key, [media.norm(h[0]) for h in H], autojunk=False).get_opcodes():
        if op == "equal":
            for n in range(j - i):
                T[i + n] = H[k + n][1:]
        elif j > i:
            if "".join(key[i:j]) != "".join(media.norm(h[0]) for h in H[k:l]):
                print("CHECK script:", " ".join(w[1] for w in W[i:j]), "| heard:", " ".join(h[0] for h in H[k:l]) or "nothing")
            s = H[k][1] if k < len(H) else H[-1][2]
            e = H[l - 1][2] if l > k else (H[k][1] if k < len(H) else s + .3 * (j - i))
            for n in range(j - i):
                T[i + n] = (s + (e - s) * n / (j - i), s + (e - s) * (n + 1) / (j - i))
    loud = media.level(snd) > -48
    out, total = [], len(snd) / media.SR
    for i, (gi, w, big) in enumerate(W):
        s, e = T[i]
        if i == 0 or s - T[i - 1][1] > .12:      # snap to the real start of the sound after a pause
            x = min(int(s * 100), len(loud) - 1)
            while x > 0 and loud[x - 1] and s - x / 100 < .25:
                x -= 1
            s = x / 100
        ix = [n for n, v in enumerate(W) if v[0] == gi]
        out.append(dict(group=gi, text=" ".join(W[n][1] for n in ix), word=ix.index(i), start=s, end=e, big=big))
    f = lambda t: round(t * 30)
    for i, o in enumerate(out):
        nx = out[i + 1]["start"] if i + 1 < len(out) else total
        o["end"] = nx if nx - o["end"] < .35 else o["end"] + .25
        o["f0"], o["f1"] = f(o["start"]), f(min(o["end"], total))
    for i in range(1, len(out)):
        out[i]["f0"] = max(out[i]["f0"], out[i - 1]["f0"] + 2)
        out[i - 1]["f1"] = min(max(out[i - 1]["f1"], out[i - 1]["f0"] + 1), out[i]["f0"])
    out[-1]["f1"] = max(out[-1]["f1"], out[-1]["f0"] + 1)
    keep = ("group", "text", "word", "big", "f0", "f1")
    Path(a.out).write_text(json.dumps([{k: o[k] for k in keep} for o in out], ensure_ascii=False), encoding="utf8")
    print(f"{len(out)} words in {len(groups)} groups, {out[0]['f0'] / 30:.2f} to {out[-1]['f1'] / 30:.2f} s -> {a.out}")


if __name__ == "__main__":
    main()
