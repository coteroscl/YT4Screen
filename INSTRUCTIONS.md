# INSTRUCTIONS — YouTube 4-Screen Player

How to rebuild or continue this project from scratch. If the code and this
file disagree, Claudio decides which one changes.

## Purpose
Watch 4 YouTube news channels at once in a 2x2 grid. All muted, or exactly
one with audio. (Claudio, 2026-12-21)

## Rules (non-negotiable)
1. Four quadrants, 2x2 grid. On narrow screens they stack in one column.
2. Every quadrant starts muted and autoplaying.
3. At most ONE quadrant has audio at any time. Giving audio to one mutes
   the other three. "Mute all" silences everything.
4. The audio control is a button on each quadrant's bar, NOT a click on the
   video — clicks inside the YouTube iframe never reach the page.
5. Each quadrant takes a pasted YouTube URL (Enter to load). Accept
   watch / youtu.be / live / embed / shorts URLs and raw 11-char video IDs.
6. Channels also come from an m3u playlist (`channels.m3u`, loadable in the
   header): each quadrant has a dropdown from it. First run presets Sky News,
   Associated Press, LiveNOW from FOX, ABC News (Reuters is in the playlist
   too, events only). A channel `@handle/live`
   entry resolves to its channel ID for the live embed; unknown handles ask
   for the live URL. (FOX handle is `@livenowfox`, not `@liveNOWfromFOX`.)
   The page re-reads `channels.m3u` on every load; a quadrant chosen from
   the playlist remembers the channel NAME, so a refreshed playlist moves
   it to that channel's current live URL automatically.
7. The 4 channels are remembered between sessions (localStorage).
8. A channel that blocks embedding, or a live stream that restarted under a
   new URL, shows a plain message in its quadrant — never a dead black box.
9. NEVER open as `file://` — YouTube embeds refuse local files (Error 153 on
   all four, seen 2026-12-21). Serve the folder: `python -m http.server 8765`
   in it, then `http://localhost:8765/index.html`. The page itself shows this
   warning when opened as a file.
10. Live video IDs rotate when a programme ends (Sky/FOX, seen 2026-12-21).
    Before watching, run `python update_playlist.py` in the folder: it
    rewrites `channels.m3u` with each channel's current live URL and
    patches the built-in defaults in `index.html` to match. Then reload
    the page — named quadrants follow (rule 6). A hand-pasted URL that is
    not in the playlist is a custom choice and is never auto-changed.

## Tree
```
youtube-4screen/
├── index.html        prototype v0: single file, serve via localhost (rule 9)
├── channels.m3u      news playlist feeding the quadrant dropdowns
├── update_playlist.py refresh live URLs in channels.m3u + index defaults
├── serve.bat         localhost launcher (Windows)
├── README.md         concept + status
├── INSTRUCTIONS.md   this file
├── docs/             notes, channel list
├── public/           static assets
└── src/
    ├── components/   grid, player quadrant, channel picker
    └── lib/          YouTube URL parsing, storage
```

## Workflow
- Claudio is PO; Jock builds. Work happens in GitHub branches; Claudio
  pulls in VS Code (C:\dev\youtube-4screen) to see every file and diff.
- Small commits, each one inspectable. No change to the rules above
  without Claudio's word.

## Acceptance checks
- [x] Serve via localhost, open the page: 4 preset channels, all muted.
      (Verified by Claudio 2026-12-21: all four playing; AP sometimes
      shows a holding photo while waiting for an event — normal.)
- [ ] Run `python update_playlist.py`, reload: quadrants chosen from the
      playlist show current live URLs, no re-picking by hand.
- [ ] Open index.html as a file: warning banner with the localhost fix, no Error 153.
- [ ] Pick a channel from each dropdown / paste a news URL: all 4 play muted.
- [ ] Load a different .m3u in the header: dropdowns change.
- [ ] Audio button on one quadrant: only that one is heard; the active
      quadrant is visibly marked.
- [ ] Audio button on another quadrant: audio moves, previous one mutes.
- [ ] "Mute all": silence everywhere.
- [ ] Reload the page: the same 4 channels come back.
- [ ] Paste a non-embeddable video: quadrant shows the message, grid survives.
