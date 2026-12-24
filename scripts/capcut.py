"""Read, build and adjust CapCut desktop projects through their files (tested on CapCut 10.1 for Windows).

  capcut.py list
  capcut.py inspect "Project"
  capcut.py build edit.json --template "Existing project" --name "New project"
  capcut.py captions "Project" [--size 17] [--color E46A34] [--y 0.706]
  capcut.py volume "Project" --track music --db -21
  capcut.py voice "Project" new-voice.wav --template "Existing project"   (mutes all clip sound)

Close CapCut completely first. Every change saves a backup in ~/.claude/google-flow-ads-data/capcut-backups.
The template must be one of the user's own projects with a video, a caption and an audio track; its objects are
copied so the new project matches the installed CapCut version. build never overwrites a project.

edit.json: {"shots": [{"file": "a.mp4", "in": 0.2, "len": 2.6, "zoom": 1.0, "volume": 0}],
            "overlays": [{"file": "b.png", "at": 4.0, "len": 1.2, "scale": 1, "x": 0.5, "y": 0.5}],
            "voice": "voice.wav", "sfx": "sfx.wav", "music": "music.wav", "music_db": -21, "music_fade": 2,
            "captions": "captions.json", "caption_size": 17, "caption_big": 22, "caption_color": "E46A34", "caption_y": 0.706,
            "caption_base": "FFFFFF", "caption_stroke": "1E1208", "caption_font": "C:/Windows/Fonts/x.ttf"}   (last three optional;
            a "color" on a caption in captions.json wins, for one colour per speaker)
Times are seconds. x and y are the centre as a share of the frame from the top left.
"""
import argparse, copy, datetime, json, os, shutil, subprocess, sys, time, uuid
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import media

ROOT = Path(os.environ.get("CAPCUT_PROJECTS") or os.path.expandvars(r"%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft"))
DATA = Path(os.environ.get("GFA_DATA") or Path.home() / ".claude" / "google-flow-ads-data")
MAIN = ("draft_content.json", "draft_content.json.bak", "template-2.tmp")
uid = lambda: str(uuid.uuid4()).upper()
us = lambda f: round(f) * 1000000 // 30
fr = lambda t: round(t * 30)


def running():
    if os.name != "nt" or "CAPCUT_PROJECTS" in os.environ:
        return False
    return "CapCut.exe" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe"], capture_output=True, text=True).stdout


def closed():
    if running():
        sys.exit("CapCut is still running. Ask the user to save and quit it (it can take 40 s to close). Do not force it.")


def folder(name):
    p = ROOT / name
    if not (p / "draft_content.json").exists():
        sys.exit(f"No project called {name!r}. Run: capcut.py list")
    return p


def load(p):
    return json.loads(p.read_text(encoding="utf8"))


def index(d):
    return {x["id"]: (k, x) for k, l in d["materials"].items() if isinstance(l, list) for x in l if isinstance(x, dict) and "id" in x}


def backup(p):
    to = DATA / "capcut-backups" / f"{p.name} {datetime.datetime.now():%Y-%m-%d %H%M%S %f}"
    to.mkdir(parents=True)
    for q in targets(p):
        shutil.copy2(q, to / "__".join(q.relative_to(p).parts))
    print("backup:", to)


def targets(p):
    out = []
    for q in sorted(p.rglob("*")):
        if q.name in MAIN and q.is_file() and "subdraft" not in q.parts:
            try:
                if any(t["type"] == "video" for t in load(q).get("tracks", [])):
                    out.append(q)
            except (ValueError, UnicodeDecodeError):
                pass
    return out


def change(name, fn):
    closed()
    p = folder(name)
    backup(p)
    for q in targets(p):
        d = load(q)
        msg = fn(d)
        q.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(msg, "\nReopen the project in CapCut and look at real frames.")


def track_name(d, t, M):
    m = M.get(t["segments"][0]["material_id"], ("", {}))[1] if t["segments"] else {}
    return m.get("name") or m.get("material_name") or ""


def cmd_list(a):
    for p in sorted(ROOT.iterdir()):
        if (p / "draft_content.json").exists():
            print(f"{p.name}: {load(p / 'draft_content.json')['duration'] / 1e6:.1f} s")


def cmd_inspect(a):
    d = load(folder(a.project) / "draft_content.json")
    M = index(d)
    print(f"{a.project}: {d['duration'] / 1e6:.2f} s, {d['canvas_config']['width']}x{d['canvas_config']['height']}, {d['fps']} fps")
    for t in d["tracks"]:
        v = {round(s.get("volume", 1), 3) for s in t["segments"]}
        print(f"  {t['type']}: {len(t['segments'])} pieces, volume {sorted(v)[:4]}, {track_name(d, t, M)[:50]}")
        if a.full and t["type"] != "text":
            for s in t["segments"]:
                r = s["target_timerange"]
                print(f"     {r['start'] / 1e6:7.2f} for {r['duration'] / 1e6:5.2f}  {(M[s['material_id']][1].get('material_name') or M[s['material_id']][1].get('name') or '')[:60]}")


def clone(d, seg, idx):
    s = copy.deepcopy(seg)
    s["id"] = uid()
    refs = []
    for r in seg["extra_material_refs"]:
        if r in idx and idx[r][0] not in ("audio_fades", "audio_effects", "common_mask", "beats", "material_animations"):
            k, x = idx[r]
            x = copy.deepcopy(x)
            x["id"] = uid()
            d["materials"].setdefault(k, []).append(x)
            refs.append(x["id"])
    s["extra_material_refs"] = refs
    s["common_keyframes"] = []
    return s


def keys(prop, pts):
    return {"id": uid(), "keyframe_list": [{"curveType": "Line", "graphID": "", "id": uid(), "left_control": {"x": 0.0, "y": 0.0}, "right_control": {"x": 0.0, "y": 0.0}, "time_offset": t, "values": [v]} for t, v in pts], "material_id": "", "property_type": prop}


def rgb(h):
    h = h.lstrip("#")
    return [round(int(h[i:i + 2], 16) / 255, 4) for i in (0, 2, 4)]


def pick(src):
    I = index(src)
    vid = [s for t in src["tracks"] if t["type"] == "video" for s in t["segments"] if not (I[s["material_id"]][1].get("matting") or {}).get("flag") and I[s["material_id"]][1]["type"] in ("video", "photo")]
    txt = [(t, s) for t in src["tracks"] if t["type"] == "text" for s in t["segments"]]
    aud = [(t, s) for t in src["tracks"] if t["type"] == "audio" for s in t["segments"]]
    if not (vid and txt and aud):
        sys.exit("The template project needs at least one clip, one caption and one sound.")
    vt = next(t for t in src["tracks"] if t["type"] == "video")
    return I, vt, vid[0], max(txt, key=lambda x: len(x[0]["segments"])), aud[0]


def media_prefix(I, seg):
    p = I[seg["material_id"]][1]["path"].replace("\\", "/")
    return p.split("/media/")[0] if "/media/" in p else None


def cmd_build(a):
    closed()
    e = load(Path(a.edit))
    base = Path(a.edit).resolve().parent
    here = lambda f: (base / f) if not Path(f).is_absolute() else Path(f)
    D = ROOT / a.name
    if D.exists():
        sys.exit(f"{a.name!r} already exists. Choose another name.")
    T = folder(a.template)
    src = load(T / "draft_content.json")
    I, vt, vseg, (tt, tseg), (at, aseg) = pick(src)
    PH = media_prefix(I, vseg) or media_prefix(I, aseg) or str(D).replace("\\", "/")
    wanted = [s["file"] for s in e["shots"] + e.get("overlays", [])] + [e[k] for k in ("voice", "sfx", "music") if e.get(k)]
    missing = [f for f in wanted if not here(f).exists()]
    if missing:
        sys.exit("Files not found: " + ", ".join(missing))
    info = {}
    for f in dict.fromkeys(wanted):
        photo = here(f).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
        info[f] = (photo, *media.duration(here(f)))
    for s in e["shots"]:
        ph, du, *_ = info[s["file"]]
        if not ph and s.get("in", 0) + s["len"] > du + .04:
            sys.exit(f"{s['file']} is {du:.2f} s, too short for in {s.get('in', 0)} plus {s['len']}")
    out = copy.deepcopy(src)
    for k, v in out["materials"].items():
        if isinstance(v, list):
            out["materials"][k] = []
    (D / "media").mkdir(parents=True)
    made = {}

    def put(f):
        if f not in made:
            made[f] = here(f).name if here(f).name not in made.values() else f"{len(made)}-{here(f).name}"
            shutil.copy2(here(f), D / "media" / made[f])
        return made[f], f"{PH}/media/{made[f]}"

    def vis(s, f0, layer):
        fn, path = put(s["file"])
        photo, du, w, h = info[s["file"]]
        m = copy.deepcopy(I[vseg["material_id"]][1])
        m.update(id=uid(), path=path, material_name=fn, width=w, height=h, type="photo" if photo else "video", has_audio=not photo, duration=10800000000 if photo else int(du * 1e6), unique_id="")
        m["crop"] = {k: (1.0 if ("right" in k and k.endswith("x")) or ("lower" in k and k.endswith("y")) else 0.0) for k in m.get("crop", {})} or m.get("crop")
        out["materials"]["videos"].append(m)
        g = clone(out, vseg, I)
        L = us(f0 + fr(s["len"])) - us(f0)
        g.update(material_id=m["id"], volume=float(s.get("volume", 0)), last_nonzero_volume=1.0, render_index=layer, track_render_index=layer)
        g["source_timerange"] = {"start": 0 if photo else us(fr(s.get("in", 0))), "duration": L}
        g["target_timerange"] = {"start": us(f0), "duration": L}
        k = float(s.get("scale", 1))
        g["clip"]["scale"] = {"x": k, "y": k}
        g["clip"]["transform"] = {"x": 2 * s.get("x", .5) - 1, "y": 1 - 2 * s.get("y", .5)}
        z = s.get("zoom") or (1.06 if photo and layer == 0 else None)
        if z:
            g["common_keyframes"] = [keys(ax, [(0, k), (L, k * z)]) for ax in ("KFTypeScaleX", "KFTypeScaleY")]
        return g

    main_t = copy.deepcopy(vt)
    main_t.update(id=uid(), segments=[])
    pos = 0.0
    for s in e["shots"]:
        f0, f1 = fr(pos), fr(pos + s["len"])
        main_t["segments"].append(vis({**s, "len": (f1 - f0) / 30}, f0, 0))
        pos += s["len"]
    tot = us(fr(pos))
    out["tracks"] = [main_t]
    lanes = []
    for s in sorted(e.get("overlays", []), key=lambda x: x["at"]):
        lane = next((l for l in lanes if l["end"] <= fr(s["at"])), None)
        if lane is None:
            t = copy.deepcopy(vt)
            t.update(id=uid(), segments=[])
            lane = {"t": t, "end": 0}
            lanes.append(lane)
            out["tracks"].append(t)
        lane["t"]["segments"].append(vis(s, fr(s["at"]), lanes.index(lane) + 1))
        lane["end"] = fr(s["at"]) + fr(s["len"])
    if e.get("captions"):
        out["tracks"].append(caption_track(out, I, tt, tseg, load(here(e["captions"])), e))
    for kind in ("voice", "sfx", "music"):
        if e.get(kind):
            fn, path = put(e[kind])
            L = min(tot, int(info[e[kind]][1] * 1e6))
            out["tracks"].append(sound(out, I, at, aseg, kind.title() + " - " + Path(fn).stem, path, L, e.get(f"{kind}_db", -21 if kind == "music" else 0), e.get("music_fade", 2) if kind == "music" else 0))
    now = int(time.time() * 1e6)
    did = uid()
    out.update(id=uid(), duration=tot, time_marks=None, cover=None, keyframe_graph_list=[], relationships=[], group_container=None)
    out["keyframes"] = {k: [] if isinstance(v, list) else v for k, v in out["keyframes"].items()}
    txt = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
    for f in ("draft_content.json", "draft_info.json"):
        (D / f).write_text(txt, encoding="utf8")
    fold = str(D).replace("\\", "/")
    size = sum(x.stat().st_size for x in (D / "media").iterdir())
    m = load(T / "draft_meta_info.json")
    m.update(draft_id=did, draft_name=a.name, draft_fold_path=fold, tm_draft_create=now, tm_draft_modified=now, tm_duration=tot, draft_timeline_materials_size_=size, draft_segment_extra_info=[])
    for x in m.get("draft_materials", []):
        x["value"] = []
    (D / "draft_meta_info.json").write_text(json.dumps(m, ensure_ascii=False), encoding="utf8")
    R = ROOT / "root_meta_info.json"
    (DATA / "capcut-backups").mkdir(parents=True, exist_ok=True)
    shutil.copy2(R, DATA / "capcut-backups" / f"project-list {datetime.datetime.now():%Y-%m-%d %H%M%S %f}.json")
    r = load(R)
    x = copy.deepcopy(next((q for q in r["all_draft_store"] if q["draft_name"] == a.template), r["all_draft_store"][0]))
    x.update(draft_id=did, draft_name=a.name, draft_fold_path=fold, draft_cover=fold + "\\draft_cover.jpg", draft_json_file=fold + "\\draft_content.json", tm_draft_create=now, tm_draft_modified=now, tm_duration=tot, draft_timeline_materials_size=size)
    r["all_draft_store"].insert(0, x)
    R.write_text(json.dumps(r, ensure_ascii=False), encoding="utf8")
    print(f"built {a.name!r}: {tot / 1e6:.2f} s, {len(main_t['segments'])} shots, {sum(len(l['t']['segments']) for l in lanes)} overlays. Open it in CapCut and check real frames.")


def styled(base, text, word, size, color, plain=(1, 1, 1), font=None, stroke=None):
    W, pos, out = text.split(" "), 0, []
    for k, w in enumerate(W):
        q = copy.deepcopy(base)
        q["size"] = size
        q["fill"]["content"]["solid"]["color"] = color if k == word else list(plain)
        if font:
            q["font"] = {"path": font, "id": ""}
        if stroke:
            for x in q.get("strokes", []):
                x["content"]["solid"]["color"] = stroke
        end = pos + len(w) + (k < len(W) - 1)
        q["range"] = [pos, end]
        out.append(q)
        pos = end
    return json.dumps({"text": text, "styles": out}, ensure_ascii=False, separators=(",", ":"))


def caption_track(d, I, tt, tseg, caps, e):
    m0 = I[tseg["material_id"]][1]
    sty = json.loads(m0["content"])["styles"][0]
    t = copy.deepcopy(tt)
    t.update(id=uid(), segments=[])
    for i, c in enumerate(caps):
        size = e.get("caption_big", 22) if c.get("big") else e.get("caption_size", 17)
        m = copy.deepcopy(m0)
        m.update(id=uid(), content=styled(sty, c["text"], c["word"], size, rgb(c.get("color") or e.get("caption_color", "FFC82D")), rgb(e.get("caption_base", "FFFFFF")), e.get("caption_font"), rgb(e["caption_stroke"]) if e.get("caption_stroke") else None), font_size=float(size))
        if e.get("caption_font"):
            m.update(font_path=e["caption_font"], font_id="", font_resource_id="", font_name="", font_title="none", fonts=[])
        d["materials"].setdefault("texts", []).append(m)
        s = clone(d, tseg, I)
        L = us(c["f1"]) - us(c["f0"])
        s.update(material_id=m["id"], render_index=15000 + i)
        s["target_timerange"] = {"start": us(c["f0"]), "duration": L}
        if s.get("source_timerange") is not None:
            s["source_timerange"] = {"start": 0, "duration": L}
        s["clip"]["scale"] = {"x": 1.0, "y": 1.0}
        s["clip"]["transform"] = {"x": 2 * e.get("caption_x", .5) - 1, "y": 1 - 2 * e.get("caption_y", .706)}
        t["segments"].append(s)
    return t


def sound(d, I, at, aseg, name, path, L, db, fade):
    t = copy.deepcopy(at)
    t.update(id=uid(), segments=[])
    m = copy.deepcopy(I[aseg["material_id"]][1])
    m.update(id=uid(), name=name, path=path, duration=L, unique_id="")
    d["materials"].setdefault("audios", []).append(m)
    s = clone(d, aseg, I)
    v = 10 ** (db / 20)
    s.update(material_id=m["id"], volume=v, last_nonzero_volume=v)
    s["source_timerange"] = {"start": 0, "duration": L}
    s["target_timerange"] = {"start": 0, "duration": L}
    if fade:
        F = min(int(fade * 1e6), L // 2)
        s["common_keyframes"] = [keys("KFTypeVolume", [(0, v), (L - F, v), (L, 0.0)])]
    t["segments"] = [s]
    return t


def cmd_captions(a):
    def fn(d):
        T = {m["id"]: m for m in d["materials"]["texts"]}
        tr = max((t for t in d["tracks"] if t["type"] == "text"), key=lambda t: len(t["segments"]), default=None)
        if tr is None:
            sys.exit("No captions in this project.")
        n = 0
        for s in tr["segments"]:
            m = T[s["material_id"]]
            j = json.loads(m["content"])
            for q in j["styles"]:
                if a.size:
                    q["size"] = a.size
                    m["font_size"] = float(a.size)
                if a.color:
                    c = q["fill"]["content"]["solid"]
                    if min(c["color"]) < .97:       # leave the white words white
                        c["color"] = rgb(a.color)
            m["content"] = json.dumps(j, ensure_ascii=False, separators=(",", ":"))
            if a.y:
                s["clip"]["transform"]["y"] = 1 - 2 * a.y
            n += 1
        return f"{n} captions updated"
    change(a.project, fn)


def cmd_volume(a):
    def fn(d):
        M = index(d)
        v = 10 ** (a.db / 20)
        hit = [t for t in d["tracks"] if t["type"] == "audio" and a.track.lower() in track_name(d, t, M).lower()]
        if len(hit) != 1:
            sys.exit(f"{len(hit)} sound tracks match {a.track!r}: " + ", ".join(track_name(d, t, M) for t in d["tracks"] if t["type"] == "audio"))
        for s in hit[0]["segments"]:
            old = s["volume"] or 1
            s["volume"] = s["last_nonzero_volume"] = v
            for k in s["common_keyframes"]:
                if k["property_type"] == "KFTypeVolume":
                    for q in k["keyframe_list"]:
                        q["values"] = [q["values"][0] * v / old]
        return f"{track_name(d, hit[0], M)} set to {a.db} dB"
    change(a.project, fn)


def cmd_voice(a):
    f = Path(a.file).resolve()
    if not f.exists():
        sys.exit("Voice file not found.")
    closed()
    p = folder(a.project)
    src = load(folder(a.template or a.project) / "draft_content.json")
    I, *_, (at, aseg) = pick(src)
    PH = media_prefix(I, aseg) or str(p).replace("\\", "/")
    (p / "media").mkdir(exist_ok=True)
    to = p / "media" / f"voice {datetime.datetime.now():%m%d%H%M%S}{f.suffix}"
    shutil.copy2(f, to)
    du = int(media.duration(f)[0] * 1e6)

    def fn(d):
        M = index(d)
        n = 0
        for t in d["tracks"]:
            for s in t["segments"]:
                if t["type"] == "video" and s["volume"]:
                    s["volume"] = 0.0
                    n += 1
        old = [t for t in d["tracks"] if t["type"] == "audio" and "voice" in track_name(d, t, M).lower()]
        for t in old:
            d["tracks"].remove(t)
        d["tracks"].append(sound(d, I, at, aseg, "Voice - " + f.stem, f"{PH}/media/{to.name}", min(du, d["duration"]), 0, 0))
        return f"new voice added, {n} clips muted, {len(old)} old voice tracks removed"
    change(a.project, fn)


def main():
    sys.stdout.reconfigure(encoding="utf8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("list").set_defaults(fn=cmd_list)
    p = sp.add_parser("inspect"); p.add_argument("project"); p.add_argument("--full", action="store_true"); p.set_defaults(fn=cmd_inspect)
    p = sp.add_parser("build"); p.add_argument("edit"); p.add_argument("--template", required=True); p.add_argument("--name", required=True); p.set_defaults(fn=cmd_build)
    p = sp.add_parser("captions"); p.add_argument("project"); p.add_argument("--size", type=float); p.add_argument("--color"); p.add_argument("--y", type=float); p.set_defaults(fn=cmd_captions)
    p = sp.add_parser("volume"); p.add_argument("project"); p.add_argument("--track", required=True); p.add_argument("--db", type=float, required=True); p.set_defaults(fn=cmd_volume)
    p = sp.add_parser("voice"); p.add_argument("project"); p.add_argument("file"); p.add_argument("--template"); p.set_defaults(fn=cmd_voice)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
