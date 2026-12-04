"""Token usage and session time from an agent's local session logs (Claude Code JSONL).

Usage: python3 session_usage.py <log folder> [--gap-seconds 300]
Prints counts only: per day, per model, totals. Reads the logs; writes nothing.
"""
import argparse
import collections
import glob
import json
import os
from datetime import datetime

FIELDS = (("in", "input_tokens"), ("out", "output_tokens"), ("cache_write", "cache_creation_input_tokens"), ("cache_read", "cache_read_input_tokens"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--gap-seconds", type=int, default=300, help="a pause longer than this counts as this long")
    a = ap.parse_args()
    root = os.path.expanduser(a.folder)
    files = sorted(set(glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True)))
    seen = set()
    day = collections.defaultdict(collections.Counter)
    model = collections.defaultdict(collections.Counter)
    stamps = collections.defaultdict(list)
    for f in files:
        top = os.path.dirname(f) == root
        with open(f, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                t = o.get("timestamp")
                if not isinstance(t, str):
                    continue
                try:
                    ts = datetime.fromisoformat(t.replace("Z", "+00:00")).timestamp()
                except ValueError:
                    continue
                d = t[:10]
                kind = o.get("type")
                m = o.get("message") or {}
                if kind in ("user", "assistant"):
                    stamps[d].append(ts)
                if kind == "user" and top and not o.get("isMeta") and isinstance(m.get("content"), str):
                    day[d]["prompts"] += 1
                u = m.get("usage")
                if kind != "assistant" or not u:
                    continue
                key = (m.get("id"), o.get("requestId"))  # one response is logged several times
                if key in seen:
                    continue
                seen.add(key)
                cc = u.get("cache_creation") or {}
                for c in (day[d], model[m.get("model")]):
                    for short, name in FIELDS:
                        c[short] += u.get(name) or 0
                    c["cache_write_5m"] += cc.get("ephemeral_5m_input_tokens") or 0
                    c["cache_write_1h"] += cc.get("ephemeral_1h_input_tokens") or 0
                    c["turns"] += 1
    cols = ["prompts", "turns", "in", "out", "cache_write", "cache_read"]
    print("log files", len(files))
    print("day", *cols, "session_hours", sep="\t")
    total = collections.Counter()
    hours = 0.0
    for d in sorted(set(day) | set(stamps)):
        ts = sorted(stamps[d])
        h = sum(min(b - x, a.gap_seconds) for x, b in zip(ts, ts[1:])) / 3600
        hours += h
        total.update(day[d])
        print(d, *(day[d][c] for c in cols), round(h, 1), sep="\t")
    print("TOTAL", *(total[c] for c in cols), round(hours, 1), sep="\t")
    print()
    print("model", "turns", "in", "out", "cache_write_5m", "cache_write_1h", "cache_read", sep="\t")
    for k, c in sorted(model.items(), key=lambda kv: -kv[1]["turns"]):
        if c["out"] or c["cache_read"]:
            print(k, c["turns"], c["in"], c["out"], c["cache_write_5m"], c["cache_write_1h"], c["cache_read"], sep="\t")


if __name__ == "__main__":
    main()
