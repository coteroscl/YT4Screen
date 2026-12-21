#!/usr/bin/env python3
"""Refresh channels.m3u with each channel's CURRENT live video URL.

Live video IDs rotate when a programme ends, and the
embed/live_stream?channel= trick is unreliable for some channels
(Sky News, LiveNOW from FOX). Run this before watching:

    python update_playlist.py

Then reload the page: it re-reads channels.m3u on load and points every
quadrant chosen from the playlist at that channel's current URL. This
script also patches the built-in defaults in index.html, so a first run
(or a missing channels.m3u) starts from the same fresh URLs.
"""
import re
import urllib.request
from pathlib import Path

CHANNELS = [
    ("Sky News", "skynews"),
    ("Associated Press", "associatedpress"),
    ("LiveNOW from FOX", "livenowfox"),
    ("ABC News", "abcnews"),
    ("Reuters (events only)", "reuters"),
]

def current_live_id(handle: str) -> str | None:
    req = urllib.request.Request(
        f"https://www.youtube.com/@{handle}/live",
        headers={"User-Agent": "Mozilla/5.0"},
    )
    html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    m = re.search(r'"videoId":"([A-Za-z0-9_-]{11})"', html)
    return m.group(1) if m else None

def main() -> None:
    lines = ["#EXTM3U"]
    for name, handle in CHANNELS:
        vid = current_live_id(handle)
        url = (f"https://www.youtube.com/watch?v={vid}" if vid
               else f"https://www.youtube.com/@{handle}/live")
        print(f"{name}: {url}")
        lines += [f'#EXTINF:-1 group-title="News",{name}', url]
    m3u = "\n".join(lines) + "\n"
    out = Path(__file__).with_name("channels.m3u")
    out.write_text(m3u, encoding="utf-8")
    print(f"Wrote {out}")
    index = Path(__file__).with_name("index.html")
    if index.exists():
        html = index.read_text(encoding="utf-8")
        patched, n = re.subn(
            r"(const DEFAULT_M3U = `).*?(`;)",
            lambda m: m.group(1) + m3u.rstrip("\n") + m.group(2),
            html, count=1, flags=re.S,
        )
        if n:
            index.write_text(patched, encoding="utf-8")
            print(f"Patched defaults in {index}")
        else:
            print(f"WARNING: DEFAULT_M3U block not found in {index}")

if __name__ == "__main__":
    main()
