#!/usr/bin/env python3
"""swipe.py - rank collected videos by how far each beat its OWN channel median, then name the formula.

    python3 swipe.py collected.json
    python3 swipe.py a.json b.json --min 2.0 --json
"""
import argparse, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hookscore import classify as _classify  # noqa: E402

SHORT_MAX = 180


def classify(title):
    return _classify(title)[0]


def videos(node, channel=None):
    if isinstance(node, list):
        for n in node:
            yield from videos(n, channel)
        return
    if not isinstance(node, dict):
        return
    ch = node.get("channel") or node.get("uploader") or node.get("playlist_uploader") or channel
    if "entries" in node or "videos" in node:
        yield from videos(node.get("entries") or node.get("videos") or [], ch)
        return
    views = node.get("views", node.get("view_count"))
    try:
        views = float(str(views).replace(",", "")) if views is not None else None
    except ValueError:
        views = None
    yield {"channel": ch or "?", "title": node.get("title") or "", "views": views,
           "url": node.get("url") or node.get("webpage_url") or "", "duration": node.get("duration")}


def fmt(v):
    d = v["duration"]
    if d is None:
        return "video"
    return "short" if float(d) <= SHORT_MAX else "long"


def rank(rows, lo=1.5):
    by, missing = {}, 0
    for v in rows:
        if v["views"] is None:
            missing += 1
            continue
        by.setdefault((v["channel"], fmt(v)), []).append(v)
    out, thin = [], []
    for (ch, kind), vids in by.items():
        if len(vids) < 4:
            thin.append((ch if kind == "video" else f"{ch} [{kind}s]", len(vids)))
            continue
        med = statistics.median(v["views"] for v in vids)
        for v in vids:
            m = v["views"] / med if med else 0
            out.append({"channel": ch, "format": kind, "title": v["title"], "views": int(v["views"]),
                        "median": int(med), "multiple": round(m, 2), "formula": classify(v["title"]),
                        "url": v["url"]})
    out = [r for r in out if r["multiple"] >= lo]
    out.sort(key=lambda r: -r["multiple"])
    return out, thin, missing, len(by)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+", help="collected.json, or yt-dlp -J output, one or more")
    p.add_argument("--min", type=float, default=1.5, help="lowest multiple worth showing")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    rows = []
    for f in a.files:
        if not os.path.exists(f):
            p.error(f"no such file: {f}")
        rows += list(videos(json.load(open(f, encoding="utf-8-sig"))))
    out, thin, missing, groups = rank(rows, a.min)
    if a.json:
        print(json.dumps({"outliers": out, "skipped_thin_channels": thin, "missing_views": missing},
                         indent=1, ensure_ascii=False))
        return
    print(f"\n  {len(rows)} videos, {groups} channel groups, outliers at {a.min}x or better\n")
    for r in out[:25]:
        tag = "" if r["format"] == "video" else f"[{r['format']}] "
        print(f"    {r['multiple']:5.2f}x  {r['views']:>9,}  vs {r['median']:>9,} median   {r['channel'][:22]:<22} {tag}{r['title'][:52]}")
        print(f"            {r['formula']}")
    if not out:
        print("    nothing cleared the threshold - collect more per channel or lower --min")
    if thin:
        print(f"\n  skipped {len(thin)} group(s) with under 4 videos collected - a median off one or")
        print("  two videos is not a median: " + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    if missing:
        print(f"\n  left out {missing} video(s) with no view count - flat listings sometimes omit it")
    counts = {}
    for r in out:
        counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    if counts:
        print("\n  formulas among the outliers")
        for f, n in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"    {n:2d}x  {f}")
    print()


if __name__ == "__main__":
    main()
