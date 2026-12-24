"""The learning system. Standard library only.

  learn.py check prompt.txt --kind video --script script.md [--say "Brand=Phonetic"]
  learn.py take --ad NAME --shot 3A --result fail --cause identity-drift --credits 12 ...
  learn.py result --ad NAME --metric ctr --value 1.8 --spend 120 [--note ...]
  learn.py stats [--ad NAME]
  learn.py test
  learn.py sync [--to FOLDER]

Shared knowledge lives in the skill folder (learning/). Anything about a real brand, the take log and
the ad results live in the private data folder, which is never copied to the export folder:
  ~/.claude/google-flow-ads-data   (override with GFA_DATA)
"""
import argparse, collections, datetime, json, os, re, shutil, sys, unicodedata, zipfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("GFA_DATA") or Path.home() / ".claude" / "google-flow-ads-data")
RULES = SKILL / "learning" / "rules.json"
LESSONS = SKILL / "learning" / "lessons.md"
PROVEN = SKILL / "learning" / "proven-prompts.md"
SKIP = {"__pycache__", ".git", ".DS_Store"}


def read_jsonl(p):
    return [json.loads(l) for l in p.read_text(encoding="utf8").splitlines() if l.strip()] if p.exists() else []


def append_jsonl(p, row):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def config():
    p = DATA / "config.json"
    return json.loads(p.read_text(encoding="utf8")) if p.exists() else {}


# ---------- prompt check ----------

def words(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return re.findall(r"[a-z0-9]+", "".join(c for c in t if not unicodedata.combining(c)).replace("'", "").replace("\u2019", ""))


DIALOGUE = re.compile(r"\bsays?: ?(.+?)(?= She says the line| He says the line|\n|$)", re.S)


def spoken(prompt):
    return [m.group(1).strip() for m in DIALOGUE.finditer(prompt)]


def rule_hits(rule, prompt, kind):
    if rule["kind"] not in ("any", kind):
        return False
    if rule.get("when") and not re.search(rule["when"], prompt, re.I | re.S):
        return False
    if rule.get("unless") and re.search(rule["unless"], prompt, re.I | re.S):
        return False
    if "forbid" in rule:
        m = re.search(rule["forbid"], prompt, re.S | (0 if rule.get("case") else re.I))
        return m.group(0)[:70] if m else False
    return "missing" if not re.search(rule["require"], prompt, re.I | re.S) else False


def check_prompt(prompt, kind="video", script=None, say=(), rules=None, skip=()):
    out = []
    for r in rules if rules is not None else json.loads(RULES.read_text(encoding="utf8")):
        if r["id"] in skip:
            continue
        hit = rule_hits(r, prompt, kind)
        if hit:
            out.append((r["level"], r["id"], r["lesson"], r["fix"], hit))
    if kind == "video":
        sec = re.search(r"\b(\d+)-second", prompt)
        n = sum(len(words(s)) for s in spoken(prompt))
        if sec and n:
            rate = n / int(sec.group(1))
            if rate > 3.2:
                out.append(("error", "speech-rate", "L10", f"{n} words in {sec.group(1)} s is {rate:.1f} a second. Use a longer clip or split at a sentence end", ""))
    if script:
        full = " " + " ".join(words(script)) + " "
        for s in spoken(prompt):
            t = s
            for pair in say:
                real, sound = pair.split("=", 1)
                t = re.sub(re.escape(sound), real, t, flags=re.I)
            if f" {' '.join(words(t))} " not in full:
                out.append(("error", "script-exact", "L01", "This spoken line is not in the approved script word for word. Copy it from the script, or ask the user first", s[:90]))
    return out


def cmd_check(a):
    script = Path(a.script).read_text(encoding="utf8") if a.script else None
    bad = 0
    for f in a.files:
        txt = Path(f).read_text(encoding="utf8")
        blocks = re.findall(r"```text\n(.*?)```", txt, re.S) or [txt]
        for i, b in enumerate(blocks, 1):
            kind = a.kind
            if kind == "auto":
                kind = "video" if re.search(r"\b\d+-second", b) else "image"
            res = check_prompt(b.strip(), kind, script, a.say or [])
            bad += sum(r[0] == "error" for r in res)
            name = f"{Path(f).name}" + (f" block {i}" if len(blocks) > 1 else "")
            print(f"{'OK  ' if not res else 'LOOK'} {name} ({kind})")
            for lvl, rid, les, fix, hit in res:
                print(f"     {lvl.upper()} [{rid}, {les}] {fix}" + (f"  <- {hit!r}" if hit not in ("missing", "") else ""))
    if script is None:
        print("NOTE: no --script given, so spoken lines were not compared with the approved script.")
    return 1 if bad else 0


# ---------- records ----------

def cmd_take(a):
    row = {k: v for k, v in vars(a).items() if k not in ("fn", "cmd") and v is not None}
    row.setdefault("date", str(datetime.date.today()))
    if a.result != "pass" and not a.cause:
        sys.exit("A fail or a block needs --cause, otherwise nothing can be learned from it.")
    append_jsonl(DATA / "takes.jsonl", row)
    print("logged", row["ad"], row["shot"], row["result"])
    if a.result != "pass":
        known = lesson_index()
        hit = [i for i, l in known.items() if a.cause in l["causes"]]
        print("Matching lessons:", ", ".join(f"{i} {known[i]['title']}" for i in hit) or "none. Write a new one in learning/lessons.md once the cause is confirmed.")


def cmd_result(a):
    append_jsonl(DATA / "results.jsonl", dict(date=str(datetime.date.today()), ad=a.ad, metric=a.metric, value=a.value, spend=a.spend, note=a.note))
    print("logged result for", a.ad)


def lesson_index():
    out = {}
    for block in re.split(r"(?m)^### ", LESSONS.read_text(encoding="utf8"))[1:]:
        head = block.splitlines()[0]
        m = re.match(r"(L\d+)\. (.+)", head)
        if not m:
            continue
        g = lambda k: (re.search(rf"(?m)^- \*\*{k}:\*\* (.+)$", block) or [None, ""])[1]
        out[m[1]] = dict(title=m[2], causes=re.findall(r"`([a-z-]+)`", g("Cause tags")), status=g("Status"), learned=(re.search(r"\d{4}-\d\d-\d\d", g("Learned")) or [""])[0], block=block)
    return out


def cmd_stats(a):
    T = [t for t in read_jsonl(DATA / "takes.jsonl") if not a.ad or t["ad"] == a.ad]
    if not T:
        return print("No takes logged yet.")
    ads = collections.OrderedDict()
    for t in T:
        ads.setdefault(t["ad"], []).append(t)
    print(f"{'ad':<22}{'shots':>6}{'takes':>6}{'first-take pass':>17}{'credits':>9}{'wasted':>8}")
    for ad, L in ads.items():
        first = {}
        for t in L:
            first.setdefault(t["shot"], t)
        ok = sum(t["result"] == "pass" for t in first.values())
        cr = sum(t.get("credits") or 0 for t in L)
        waste = sum(t.get("credits") or 0 for t in L if t["result"] != "pass")
        print(f"{ad:<22}{len(first):>6}{len(L):>6}{f'{ok}/{len(first)} ({100*ok//len(first)}%)':>17}{cr:>9}{waste:>8}")
    C = collections.Counter(t["cause"] for t in T if t["result"] != "pass")
    if C:
        print("\nWhy takes failed:", ", ".join(f"{k} x{n}" for k, n in C.most_common()))
    L = lesson_index()
    rep = []
    for i, l in L.items():
        later = [t for t in T if t["result"] != "pass" and t["cause"] in l["causes"] and l["learned"] and t["date"] > l["learned"]]
        if later:
            rep.append(f"  {i} {l['title']}: failed again {len(later)}x after it was learned. The fix is too weak or not being used: strengthen it.")
    known = {c for l in L.values() for c in l["causes"]}
    for c in C:
        if c not in known:
            rep.append(f"  '{c}' has no lesson yet.")
    print("\nNeeds work:\n" + "\n".join(rep) if rep else "\nNo lesson has failed again since it was learned.")
    R = [r for r in read_jsonl(DATA / "results.jsonl") if not a.ad or r["ad"] == a.ad]
    if R:
        print("\nAd results:")
        for r in R:
            print(f"  {r['date']} {r['ad']}: {r['metric']} {r['value']}" + (f", spend {r['spend']}" if r.get("spend") else "") + (f" ({r['note']})" if r.get("note") else ""))


# ---------- self test ----------

def problems():
    P = []
    rules = json.loads(RULES.read_text(encoding="utf8"))
    L = lesson_index()
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        P.append("two rules share an id")
    for r in rules:
        k = "video" if r["kind"] == "any" else r["kind"]
        if not rule_hits(r, r["bad"], k):
            P.append(f"rule {r['id']} misses its own bad example")
        if rule_hits(r, r["good"], k):
            P.append(f"rule {r['id']} wrongly flags its good example")
        if r["lesson"] not in L:
            P.append(f"rule {r['id']} points to missing lesson {r['lesson']}")
    for i, l in L.items():
        if not l["status"].startswith(("proven", "trial", "retired")):
            P.append(f"{i} needs a status: proven, trial or retired")
        if not l["causes"]:
            P.append(f"{i} has no cause tags")
        for ref in re.findall(r"`((?:references|learning|scripts)/[^`\s]+)`", l["block"]):
            if not (SKILL / ref).exists():
                P.append(f"{i} points to missing file {ref}")
    # a new rule must never reject a prompt that already worked
    for m in re.finditer(r"(?m)^### (P\d+)\..*?\n(.*?)(?=^### |\Z)", PROVEN.read_text(encoding="utf8"), re.S | re.M):
        for b in re.findall(r"```text\n(.*?)```", m[2], re.S):
            kind = "video" if "-second" in b else "image"
            for lvl, rid, *_ in check_prompt(b.strip(), kind, skip=("unfilled-bracket",)):
                if lvl == "error":
                    P.append(f"proven prompt {m[1]} is rejected by rule {rid}")
    sk = (SKILL / "SKILL.md").read_text(encoding="utf8")
    for ref in set(re.findall(r"`((?:references|learning|scripts)/[^`\s*]+)`", sk)):
        if not (SKILL / ref).exists():
            P.append(f"SKILL.md points to missing file {ref}")
    if len(sk.splitlines()) > 500:
        P.append("SKILL.md is over 500 lines")
    return P, len(rules), len(L)


def cmd_test(a):
    P, r, l = problems()
    print("\n".join("FAIL " + p for p in P) if P else f"All good: {r} rules, {l} lessons, proven prompts still pass.")
    return 1 if P else 0


# ---------- export ----------

LEAKS = [(r"[\w.+-]+@(?:gmail|outlook|yahoo|hotmail|icloud|proton)\.\w+", "email address"), (r"[A-Z]:\\+Users\\+(?!you\b|<|name\b)\w+", "path with a user name"),
         (r"/(?:Users|home)/(?!you\b|<|name\b)\w+/", "path with a user name"), (r"\b(?:sk-(?:ant-|proj-)?\w{20,}|AIza[\w-]{30,}|gh[po]_\w{30,}|xox[bp]-[\w-]{20,})", "key or token")]


def files():
    return [p for p in sorted(SKILL.rglob("*")) if p.is_file() and not (set(p.relative_to(SKILL).parts) & SKIP) and p.suffix != ".pyc"]


def cmd_sync(a):
    P, *_ = problems()
    cfg = config()
    pats = LEAKS + [(r"\b" + re.escape(w), "private word") for w in cfg.get("private_words", [])]
    for p in files():
        if p.suffix.lower() in (".md", ".py", ".json", ".txt", ""):
            t = p.read_text(encoding="utf8", errors="replace")
            for pat, why in pats:
                m = re.search(pat, t, re.I)
                if m:
                    P.append(f"{p.relative_to(SKILL)}: {why} ({m.group(0)!r})")
    if P:
        print("Nothing exported. Fix these first:\n" + "\n".join("  " + x for x in P))
        return 1
    to = a.to or cfg.get("export_dir")
    if not to:
        sys.exit("No export folder. Pass --to FOLDER once and it will be remembered.")
    to = Path(to).expanduser().resolve()
    if to == SKILL:
        sys.exit("The export folder must not be the installed skill itself.")
    if to.exists() and any(to.iterdir()) and not (to / "SKILL.md").exists():
        sys.exit(f"{to} has other files in it, so I left it alone.")
    if a.to:
        DATA.mkdir(parents=True, exist_ok=True)
        cfg["export_dir"] = str(to)
        (DATA / "config.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf8")
    keep = {p.relative_to(SKILL) for p in files()}
    n = 0
    for r in keep:
        d = to / r
        if not d.exists() or d.read_bytes() != (SKILL / r).read_bytes():
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(SKILL / r, d)
            n += 1
    gone = [p for p in to.rglob("*") if p.is_file() and not (set(p.relative_to(to).parts) & SKIP) and p.relative_to(to) not in keep]
    pack = to.parent / (SKILL.name + ".skill")
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_DEFLATED) as z:
        for r in sorted(keep):
            z.write(SKILL / r, (Path(SKILL.name) / r).as_posix())
    print(f"{n} files updated in {to}\nPackage: {pack}")
    if gone:
        print("Only in the export folder, not touched:", ", ".join(str(p.relative_to(to)) for p in gone))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("check"); p.set_defaults(fn=cmd_check)
    p.add_argument("files", nargs="+"); p.add_argument("--kind", choices=["auto", "video", "image"], default="auto")
    p.add_argument("--script"); p.add_argument("--say", action="append", help='phonetic spelling, "Real=Sound"')
    p = sp.add_parser("take"); p.set_defaults(fn=cmd_take)
    for k in ("ad", "shot"):
        p.add_argument("--" + k, required=True)
    p.add_argument("--result", required=True, choices=["pass", "fail", "blocked"])
    for k in ("cause", "note", "format", "mode", "model", "res", "date", "lesson"):
        p.add_argument("--" + k)
    p.add_argument("--credits", type=float, default=0); p.add_argument("--seconds", type=float)
    p = sp.add_parser("result"); p.set_defaults(fn=cmd_result)
    p.add_argument("--ad", required=True); p.add_argument("--metric", required=True); p.add_argument("--value", required=True, type=float)
    p.add_argument("--spend", type=float); p.add_argument("--note")
    p = sp.add_parser("stats"); p.add_argument("--ad"); p.set_defaults(fn=cmd_stats)
    p = sp.add_parser("test"); p.set_defaults(fn=cmd_test)
    p = sp.add_parser("sync"); p.add_argument("--to"); p.set_defaults(fn=cmd_sync)
    a = ap.parse_args()
    sys.exit(a.fn(a) or 0)


if __name__ == "__main__":
    main()
