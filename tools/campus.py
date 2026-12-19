"""校園寫實風製片工具。純本機，影片查核另需 FFmpeg。"""
import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    p = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    require(isinstance(p, dict) and isinstance(p.get("title"), str) and p["title"].strip(), "缺片名")
    for key in ("fps", "width", "height", "hz", "channels", "frames", "line_count"):
        require(type(p[key]) is int and p[key] >= (0 if key == "line_count" else 1), key)
    require(isinstance(p["shots"], list) and p["shots"], "缺鏡頭")
    pos, seen = 0, set()
    for s in p["shots"]:
        sid = s["id"]
        require(isinstance(sid, str) and re.fullmatch(r"S[0-9]{2,}", sid) and sid not in seen, "鏡號無效或重複")
        seen.add(sid)
        require(type(s["start"]) is int and type(s["end"]) is int and
                pos == s["start"] < s["end"], f"{sid} 空鏡長、缺格或重疊")
        pos = s["end"]
        for key in ("title", "entry", "action", "exit"):
            require(isinstance(s[key], str) and s[key].strip(), f"{sid} 缺 {key}")
        for key, prefix in (("lines", "D"), ("intros", "I")):
            require(isinstance(s[key], list), key)
            for label in s[key]:
                require(isinstance(label, str) and re.fullmatch(prefix + r"[0-9]{2,}", label)
                        and label not in seen, f"{sid} {key} ID 無效或重複")
                seen.add(label)
    require(pos == p["frames"], "尾格和片長不符")
    require(sum(x.startswith("D") for x in seen) == p["line_count"], "台詞段數不符")
    return p


def check_lines(p, path):
    expected = {(d, s["id"]) for s in p["shots"] for d in s["lines"]}
    with path.open(encoding="utf-8-sig", newline="") as inp:
        for row in csv.DictReader(inp):
            pair = row["id"], row["shot"]
            require(pair in expected, f"未排入或重複 {pair}")
            expected.remove(pair)
            for k in ("speaker", "voice_id", "display_text", "tts_input"):
                require((row[k] or "").strip(), f"{pair} 缺 {k}")
    require(not expected, f"缺少台詞 {sorted(expected)}")


def init(dest):
    dest = dest.resolve()
    require(not dest.is_relative_to(ROOT), "請在公開 repo 外建立私有工作區")
    dest.mkdir(parents=True, exist_ok=False)
    for name in ("assets", "native", "voices", "tracks", "delivery", "qa", "jobs"):
        (dest / name).mkdir()
    for name in ("plan.json", "lines.csv", "assets.csv", "HANDOFF.md", "QA.md", "shot.json"):
        shutil.copyfile(ROOT / "templates" / name, dest / name)
    print("已建立示例，請替換稿件與角色後再做拆鏡。")


def cards(p, dest):
    dest = dest.resolve()
    require(not dest.is_relative_to(ROOT), "請將鏡卡放在 repo 外")
    dest.mkdir(parents=True, exist_ok=False)
    qa = (ROOT / "templates" / "QA.md").read_text(encoding="utf-8")
    for i, s in enumerate(p["shots"]):
        prev = p["shots"][i-1]["exit"] if i else "開場"
        nxt = p["shots"][i+1]["entry"] if i+1 < len(p["shots"]) else "收尾"
        card = (f"# {s['id']} {s['title']}｜[{s['start']}, {s['end']}) @ {p['fps']} fps\n\n"
                f"前鏡尾：{prev}\n\n本鏡：{s['entry']} → {s['action']} → {s['exit']}\n\n"
                f"下鏡首：{nxt}\n\n台詞：{', '.join(s['lines']) or '無'}　"
                f"介紹：{', '.join(s['intros']) or '無'}\n\n")
        (dest / (s["id"] + ".md")).write_text(card + qa, encoding="utf-8")
    print(f"已產生 {len(p['shots'])} 份鏡卡")


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, encoding="utf-8", errors="replace")


def digest(file):
    h = hashlib.sha256()
    with file.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def audit(p, movie, out):
    movie, out = movie.resolve(), out.resolve()
    require(movie.is_file() and not out.is_relative_to(ROOT), "檢查片源及私有輸出路徑")
    data = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-of", "json", movie).stdout)
    video, sound = ([s for s in data["streams"] if s["codec_type"] == kind] for kind in ("video", "audio"))
    require(video and sound, "缺少影像或聲音")
    v, a = video[0], sound[0]
    require((v["width"], v["height"], Fraction(v["avg_frame_rate"])) ==
            (p["width"], p["height"], p["fps"]), "畫幅或平均格率不符")
    require((int(a["sample_rate"]), a["channels"]) == (p["hz"], p["channels"]), "音訊規格不符")
    pts = json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
                         "-show_entries", "frame=best_effort_timestamp_time", "-of", "json", movie).stdout)
    times = [float(r["best_effort_timestamp_time"]) for r in pts["frames"]]
    require(len(times) == p["frames"], "解碼格數不符")
    require(all(abs(t - i/p["fps"]) <= 0.001 for i, t in enumerate(times)), "時間戳偏差超過 1 ms")
    if "duration" in a:
        require(abs(float(a["duration"]) - len(times)/p["fps"]) <= 0.05, "音軌長度差超過 50 ms")
    cuts = sorted({n for s in p["shots"] for n in (s["start"], s["end"]-1)})
    out.mkdir(parents=True, exist_ok=False)
    expr = "+".join(f"eq(n\\,{n})" for n in cuts)
    run("ffmpeg", "-v", "error", "-nostdin", "-xerror", "-i", movie, "-map", "0:v:0",
        "-vf", "select=" + expr, "-fps_mode", "passthrough", "-start_number", "0",
        out / "cut_%04d.png", "-map", "0:a:0", "-f", "null", "-")
    for i, n in enumerate(cuts):
        (out / f"cut_{i:04d}.png").rename(out / f"frame_{n:06d}.png")
    report = {"sha256": digest(movie), "bytes": movie.stat().st_size, "frames": len(times),
              "fps": p["fps"], "cuts": cuts, "audio_duration": a.get("duration"),
              "visual_audio_review": "待人工看聽", "approval": "待本人審閱"}
    (out / "result.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").add_argument("dest", type=Path)
    for name in ("check", "cards", "audit"):
        parser = sub.add_parser(name)
        parser.add_argument("plan", type=Path)
        if name == "audit":
            parser.add_argument("movie", type=Path)
        if name != "check":
            parser.add_argument("dest", type=Path)
    args = ap.parse_args()
    if args.cmd == "init":
        return init(args.dest)
    p = read(args.plan)
    lines = args.plan.with_name("lines.csv")
    if lines.is_file():
        check_lines(p, lines)
    print(f"{p['title']}｜{len(p['shots'])} 鏡，{p['line_count']} 段，"
          f"{p['frames']} 格，{p['frames']/p['fps']:.3f} 秒")
    if args.cmd == "cards":
        cards(p, args.dest)
    elif args.cmd == "audit":
        audit(p, args.movie, args.dest)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(f"{exc.cmd[0]} 失敗：{exc.stderr[-500:]}")
    except (OSError, KeyError, ValueError, TypeError, ZeroDivisionError) as exc:
        sys.exit(f"檢查未完成：{exc}")
