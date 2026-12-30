# Editing

**Pick the kind of edit first.** Pace, zooms and transitions below are for ads with cutaways. A simple UGC video uses the next section and nothing else.

## Simple UGC video

1. Check every take: words, repeats, and lips that move without sound (`scripts/check_clip.py`, then the frames).
2. List the clips in script order in `plan.json`, each as a whole take at natural speed. Trim only the silence at the start and end.
3. For a pause over about 0.7 s run `python scripts/clean_cut.py joins clip.mp4` and use the frames it suggests. No match: leave the pause.
4. `clean_cut.py build plan.json cut.mp4`, look at the frames on both sides of every cut and skip.
5. Voice as in `references/voice.md`, then `clean_cut.py finish` and `clean_cut.py check`.
6. Deliver that render. It keeps the clips' own 24 fps and colors. Use CapCut only for what it adds, such as captions or lip sync.

One steady frame, plain cuts at line ends, no zooms, whips, warps or effects (L50). A before/after photo goes in a small still box, not a moving one. Match the room: no music unless asked.

## CapCut

The scripts do the assembly; the client watches, listens and exports. Tested on CapCut 10.1 for Windows. On a Mac or without CapCut, hand over the same edit list to follow by hand.

## Order of work

1. **Cut list.** For each shot: file, start inside the clip, length, line. Take the start and end from `python scripts/check_clip.py`. Time each shot to its line and cut pauses over about 0.25 s.
2. **Sound.** Finish the voice first (`references/voice.md`). Then effects on real actions, then music.
3. **Captions.** `python scripts/captions.py voice.wav captions.txt captions.json` with the script's exact words.
4. **Build.** Write `edit.json` (format at the top of `scripts/capcut.py`) and run `python scripts/capcut.py build edit.json --template "An existing project" --name "New name"`.
5. **Look.** Open it, then check a frame from every shot, both sides of every cut, the longest caption, and the last second.
6. **Client review.** Ask them to play it once with sound. Log each comment as a lesson.

## Rules for the project files

- The builder's output opened and played correctly in CapCut 10.1 (ad 3: 22 shots, 85 captions, 5 overlays, 3 sound tracks).
- Caption starts can land up to 0.4 s before the word, over the previous shot. Move each group's start to where the voice begins and never before its own shot.
- Close CapCut fully before changing a file. It can take 40 s to quit. If it is open, ask the user to save and close it. If it still runs in the background after they closed it, ask before ending it; never force it on your own.
- Set `"fps": 24` in `edit.json` when the clips are 24 fps. The default is 30, which repeats frames.
- CapCut exported darker, stronger colors than the files in two jobs, cause unknown. Check every export (L35).
- CapCut Pro tools such as lip sync cost credits. Say the price first and never buy more.
- The scripts back up first and update every copy of the project that CapCut keeps. Editing one copy alone gets undone.
- CapCut locks clips made with its own AI tools. They only work inside that project, so don't delete or move them.
- Cutouts (background removed): CapCut's Remove background, Auto, is quickest. When hair or arms must look clean on a plain wall, use `python scripts/cutout.py host.mp4 host.mov --body wide.mp4@2.2`. It keeps loose hair strands and fills in arms the clip cropped. Its files are 1120 px wide, so multiply the old scale by 1120/720 and keep the position. Allow 1 to 3 minutes per 100 frames, and run one clip at a time if memory is short.
- A body cropped at the side of the screen is normal in this style. A straight cut on the side facing the middle of the screen is a fault.
- Zoom in on every cutout over a dark and a bright background before showing the edit. Small overview frames hide bad edges.
- When exporting on a computer the client is using, ask which screen is free and keep CapCut there. If another window holds the focus, clicks are blocked: ask the client to click CapCut once.

## Look

| Element | What worked |
|---|---|
| Captions | One to three words at a time, white with a black outline, spoken word in the brand's bright color. Heavy font. Poppins Bold 17, big words 22 to 24 |
| Caption variety | Change the font and colors for each ad so they don't all look the same. With two speakers, give each their own color. Prices read best in money green |
| Caption height | About 70% down for a corner-host ad, 64% for full-screen 3D. Move them off faces and labels |
| Corner host | Left edge on the screen edge, 38% of the width, hair at about 46% down, bottom at about 91% |
| Hook banner | First 0 to 4 s, 12 to 24% down, about 80% wide |
| Stills | Slow zoom of about 5%, never frozen |
| Product name | Punch in on the label as the name is said |
| Match | Bring product shots down in vibrance and up slightly in exposure so they sit beside the host |

## Transitions

- Choose one kind per moment, not a different one at every cut. In ad 3: quick pans between fast question-and-answer shots, soft dissolves of 8 to 10 frames when time passes, plain cuts for the rest, and a slow push on every shot.
- A cut works best on movement, or when both sides share the same angle, light and color.

## Pace, for ads with cutaways

A finished ad of 47 to 53 s had 19 to 30 shots, each 1 to 4 s. No single view should hold for more than about 5 s without a punch-in. Start on movement in the first frame.

## Music

- Use tracks marked for commercial use on every platform where the ad will run. In CapCut's library, the Commercial filter, and check each track's platforms. Some are only cleared for CapCut and TikTok.
- Try CapCut's own library first; it costs no credits. Never generate music with paid credits without a yes to the exact amount.
- Start about 21 dB under the voice. Clients asked for quieter both times.
- One song is safest. Line up its natural lift with the product reveal.
- Fades: about 0.5 s in and 2 s out.

## Export settings to give the client

1080p, higher bitrate, H.264, MP4, SDR Rec.709, at the project's frame rate (24 for clips straight from Flow, 30 for mixed footage). No AI upscale or smooth motion. 2K and 4K add nothing when the clips are 720p.

Leave the export to the client unless they ask.
