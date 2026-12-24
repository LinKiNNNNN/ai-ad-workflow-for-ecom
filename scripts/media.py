"""Shared audio helpers. Needs ffmpeg, numpy and faster-whisper (pip install numpy faster-whisper)."""
import difflib, json, re, subprocess, unicodedata
import numpy as np

SR = 16000
NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten", "90": "ninety"}


def pcm(path, sr=SR):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    if r.returncode or not r.stdout:
        raise SystemExit(f"No readable sound in {path}: {r.stderr.decode(errors='replace')[:200]}")
    return np.frombuffer(r.stdout, np.float32)


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", str(path)], capture_output=True, text=True)
    j = json.loads(r.stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    return float(j["format"].get("duration") or 0), v.get("width"), v.get("height")


def norm(w):
    w = "".join(c for c in unicodedata.normalize("NFKD", w.lower()) if not unicodedata.combining(c))
    w = re.sub(r"[^a-z0-9]", "", w)
    return NUM.get(w, w)


_model = {}


def transcribe(audio, size="base.en"):
    from faster_whisper import WhisperModel
    if size not in _model:
        try:
            _model[size] = WhisperModel(size, device="cpu", compute_type="int8", local_files_only=True)
        except Exception:
            raise SystemExit(f"Speech model '{size}' is not on this computer. Ask the user before downloading it, then run once: "
                             f"python -c \"from faster_whisper import WhisperModel; WhisperModel('{size}')\"")
    seg, _ = _model[size].transcribe(audio, word_timestamps=True)
    return [(w.word.strip(), w.start, w.end) for s in seg for w in s.words if norm(w.word)]


def diff(want, heard):
    """want: list of words, heard: list of words. Returns readable differences."""
    a, b = [norm(w) for w in want], [norm(w) for w in heard]
    out = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or "".join(a[i:j]) == "".join(b[k:l]):
            continue
        out.append((op, " ".join(want[i:j]), " ".join(heard[k:l]), k, l))
    return out


def as_written(heard, say):
    """Turn a phonetic spelling the recognizer may write back into the real word."""
    m = {norm(x.split("=", 1)[1]): x.split("=", 1)[0] for x in say or []}
    return [(m.get(norm(w), w), s, e) for w, s, e in heard]


def pitch(a):
    F = []
    for k in range(0, len(a) - 1024, 320):
        x = a[k:k + 1024]
        if np.sqrt((x ** 2).mean()) < .02:
            continue
        x = x - x.mean()
        c = np.correlate(x, x, "full")[1023:]
        c = c / (c[0] + 1e-9)
        j = int(np.argmax(c[40:220])) + 40
        if c[j] > .6:
            F.append(SR / j)
    return round(float(np.median(F))) if F else None


def level(a, sr=SR, step=.01):
    h = int(sr * step)
    return 20 * np.log10(np.sqrt((a[:len(a) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-6)


def loud_edges(a, start, end, sr=SR, floor=-45):
    """Move the recognizer's first and last word times out to where the sound really starts and stops."""
    r = level(a, sr) > floor
    i, j = min(int(start * 100), len(r) - 1), min(int(end * 100), len(r) - 1)
    lo = max(0, i - 30)
    while i > lo and r[i - 1]:
        i -= 1
    hi = min(len(r) - 1, j + 30)
    while j < hi and r[j]:
        j += 1
    return i / 100, j / 100
