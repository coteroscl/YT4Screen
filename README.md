# YouTube 4-Screen Player

Watch 4 YouTube news channels at once in a 2x2 grid.
All muted, or exactly one with audio — the 🔊 button on a quadrant's bar
gives that screen the only audio (clicks inside the YouTube player never
reach the page, so it cannot be a click on the video itself).

## Concept (Claudio, 2026-12-21)
- 2x2 grid of YouTube embeds (live news channels)
- Default: all muted
- Audio button on a quadrant: that one gets audio, the other three mute
- Paste a YouTube URL per quadrant, or pick from the `channels.m3u`
  dropdown, to change channel
- Remember the 4 channels between sessions

## Structure
- `src/` — app code
- `src/components/` — grid, player quadrant, channel picker
- `src/lib/` — YouTube URL parsing, storage
- `public/` — static assets
- `docs/` — notes, channel list

## Status
Project tree created 2026-12-21. Claudio adds files / creates GitHub repo, then Jock takes the project.

Prototype v0 (2026-12-21): `index.html` — single file, but NEVER open it as
a file (YouTube embeds refuse `file://`, Error 153). Serve the folder:
`python -m http.server 8765`, then `http://localhost:8765/index.html`
(or run `serve.bat`). Verified 2026-12-21: Sky News, Associated Press,
LiveNOW from FOX and ABC News all playing muted; AP sometimes shows a
holding photo while waiting for an event.

Live IDs rotate when a programme ends. Before watching run
`python update_playlist.py` — it refreshes `channels.m3u` and the built-in
defaults in `index.html`; reload the page and quadrants chosen from the
playlist follow to the current live URL automatically. See
`INSTRUCTIONS.md` for the full rules and acceptance checks.
