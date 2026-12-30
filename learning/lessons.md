# Lessons

What went wrong on real ads, why, and the fix. Read this before writing any prompt or edit plan.

**Status:** `proven` means the fix was used and the next result was right. `trial` means it is a likely fix that has not been confirmed. `retired` means it no longer applies. How to add or change one: `learning/how-to-learn.md`.

## Script and approval

### L01. Copy the script word for word
- **Cause tags:** `script-changed`
- **What went wrong:** An ingredient line was swapped for what the product label said, and three words were dropped from another line. Both clips had to be paid for again.
- **Why:** The wording was "improved" without asking.
- **Do this:** Paste spoken lines from the approved script. If a line looks wrong, unprovable or different from the label, ask in one sentence and wait. Run `scripts/learn.py check` with `--script`.
- **Status:** proven
- **Learned:** 2026-12-22, ad 1, 2 paid retakes

### L02. Spell a brand name the way it sounds, in the prompt only
- **Cause tags:** `pronunciation`
- **What went wrong:** The voice misread an unusual brand name, in Flow and again in ElevenLabs.
- **Why:** The voice reads spelling, not intent.
- **Do this:** Get the pronunciation before the first take. Write a phonetic spelling in the prompt, for example Blendee for a brand written Blndi, and the real spelling in captions. If one read is still off, regenerate that line alone, not the whole voiceover.
- **Status:** proven
- **Learned:** 2026-12-22, both ads

## Pictures and movement

### L03. Threads or fibers on skin look like stitches
- **Cause tags:** `looks-wrong-material`
- **What went wrong:** Cotton threads snagging on a dry heel looked like the skin was sewn.
- **Why:** Thin lines crossing skin read as sutures.
- **Do this:** Show the effect on the fabric: the sheet drags and bunches slightly under the heel. Look at every body close-up as a stranger would.
- **Status:** proven
- **Learned:** 2026-12-22, ad 1, 1 paid retake

### L04. A character changes shape during a camera move
- **Cause tags:** `identity-drift`
- **What went wrong:** A character that was the back of a foot turned into the front of a foot with toes when the camera tilted away and came back.
- **Why:** Once the character leaves the frame or turns, the model redraws it from the word, not the picture.
- **Do this:** Keep the character fully in frame, keep the camera locked, and let the other thing move. State what must stay visible ("he stays seen from behind, no toes, the crack lines stay"). To land on the next cut, end on the next clip's opening frame.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2, 1 paid retake

### L05. White liquid on skin can trip the safety filter
- **Cause tags:** `blocked-liquid`
- **What went wrong:** Two cartoon shots with white lotion splashing or dripping on a character were blocked as possible sexual content.
- **Why:** Most likely the look of white liquid on bare skin. Both passed first time once the lotion was gone. Two similar shots did pass, so it is a risk, not a certainty.
- **Do this:** Show the threat instead of the splash: a pump swings in and the character flinches. It was also the funnier shot. Don't resend a blocked prompt unchanged. Blocked clips were refunded.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2, 2 blocks

### L06. A zoom that turns one thing into another looks fake
- **Cause tags:** `bad-transition`
- **What went wrong:** A zoom from skin into a desert canyon was called trash by the client. The change in subject and color was too big.
- **Why:** Start and end frames were too different, so the model faked the middle.
- **Do this:** Push into a detail on the first picture (a crack), then cut on movement to the second picture at the same angle, scale and color. Match the color of both before joining. Do it in the edit, not with a paid morph.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2

### L07. The product comes out too big, stretched, or with wrong letters
- **Cause tags:** `product-size`, `product-shape`, `label-warped`
- **What went wrong:** A small stick was drawn as big as a hand in four ads. Asking for a share of the picture, a percentage or centimetres alone did not fix it. Small label print came out as nonsense.
- **Why:** The model has no idea of real size, so it fits the product to the hand. It redraws small letters when they are small in the picture.
- **Do this:** Use P15. Attach the approved presenter and one straight, sharp product photo. List the label's lines in order. Give size only against her fingers: "as wide as two of her fingers side by side, about as tall as her middle finger, her hand is clearly much bigger than it". Let the hand reach a little toward the lens, so hand and label grow together. Before showing it, compare the product with the width of four fingers.
- **If the second try is still wrong:** paste the real product into an empty hand with `scripts/place_product.py`, and lay the label back with `scripts/fixlabel.py`. In a moving clip `scripts/labellock.py` can hold the label; stop it before the product drops, turns far or goes behind something, because the pasted label lags there.
- **Status:** proven for real-looking people: five holding pictures and seven clips, no product complaint on the finished videos. Pasting is proven for 3D ads
- **Learned:** 2026-12-30, five UGC videos. Replaces pasting as the first choice for real-looking people

### L41. The grip or the movement was guessed, not seen
- **Cause tags:** `product-mechanics`
- **What went wrong:** Notes said the cap was ringed; real footage showed a smooth cap that pulls off. An open flat palm looked unnatural. A hand "wrapped like a fist" was called a sword grip, and the stick only pressed the heel and never rubbed it.
- **Why:** Moves came from still pictures of the closed product, and the grip was chosen to fix the size.
- **Do this:** Study one slow real take of each move and write a motion card. Choose the grip a real person would use: "lightly with the fingertips, like a lip balm, a little air between stick and palm", tilted for use. Fix size with L07, not with the grip. For applying, say "slides sideways along the heel, like a glue stick on paper", and don't also say that the hand stays the same. One move per clip, started from a picture of that move.
- **Status:** proven for the twist and the fingertip grip (one clip each), trial for other moves
- **Learned:** 2026-12-30, five client videos and five UGC videos, 1 paid retake

### L08. An on-screen face seems to say the voiceover
- **Cause tags:** `mouth-moves`, `wrong-speaker`
- **What went wrong:** A character's mouth opened during a narrator's line.
- **Why:** The prompt did not say who is silent.
- **Do this:** For voiceover shots write: Nobody speaks, mouths stay closed. Add the voiceover in the edit.
- **Status:** trial
- **Learned:** 2026-12-24, ad 2, kept as it was

### L09. The last words play over closed lips
- **Cause tags:** `lip-sync`
- **What went wrong:** The prompt ended with the presenter closing her mouth, so the last sentence played over shut lips. It had to be hidden under a full-screen cutaway.
- **Why:** The model followed the ending pose instead of the speech.
- **Do this:** Never describe a closed mouth at the end. Write: Her lips form every word, and her mouth is moving whenever her voice is heard. The last word lands near the end of the shot. Every later take did.
- **Status:** proven
- **Learned:** 2026-12-22, ad 1

### L15. Extra objects appear or vanish
- **Cause tags:** `extra-object`
- **What went wrong:** A second pair of sunglasses vanished mid-shot, and an extra sandal appeared on the floor.
- **Why:** Small props are easy to duplicate when a hand or foot covers them.
- **Do this:** State the count ("one pair of sunglasses, one sandal"). First try to fix it free: start the clip after the glitch, or cover the spot in the edit.
- **Status:** proven for the free fix
- **Learned:** 2026-12-24, ad 2

### L16. Faces too small, or characters unreadable, on a phone
- **Cause tags:** `framing`, `unreadable-character`
- **What went wrong:** Eight of 20 opening pictures were too wide or unclear: tiny faces, drops that looked like ghosts, a leg standing out of a bed, a foot mascot that looked like a blob.
- **Why:** The shot was planned as a scene, not as a phone screen.
- **Do this:** Ask "would a stranger know what this is in half a second?" Fill the frame, eyes about a third down, lower third clear for captions. Fix pictures first; they cost 0 credits.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2

### L17. Product shots too vibrant
- **Cause tags:** `color-too-strong`
- **What went wrong:** Product shots looked oversaturated beside the presenter.
- **Why:** Phone footage and generated clips have different color.
- **Do this:** Raise exposure a little and lower vibrance and saturation until they sit beside the presenter. Compare them side by side.
- **Status:** proven
- **Learned:** 2026-12-23, ad 1

### L29. Long picture prompts fail, and the same room never matches twice
- **Cause tags:** `prompt-too-long`, `room-mismatch`
- **What went wrong:** Picture prompts of about 2,400 characters errored every time in the Gemini app, and resending did nothing. Shots made separately had different beds, drawers and rugs, and a man too big for the bed.
- **Why:** Most likely the length: versions under about 900 characters went through. Separate generations redraw the room.
- **Do this:** Follow the "One-shot picture recipe" in `learning/proven-prompts.md`. One approved anchor shot per camera angle, then edits of it in the same chat. After one failure, find the cause and change the prompt. Never send the same prompt a second time.
- **Status:** proven
- **Learned:** 2026-12-24, ad 3

### L31. Someone in the scene is missing from the background
- **Cause tags:** `missing-person`
- **What went wrong:** A husband talked to his wife in bed, but the bed behind him was empty in six pictures.
- **Why:** Each prompt described only the speaker.
- **Do this:** In the shot list, add a column "who else is in the room and what they are doing". Name them in the picture prompt. In the clip prompt say they keep doing it, mouth closed.
- **Status:** proven for stills, trial for clips
- **Learned:** 2026-12-24, ad 3

## Prompt basics

### L10. Too many words for the clip
- **Cause tags:** `rushed-speech`, `cut-off-line`
- **What went wrong:** Known risk, avoided so far by planning.
- **Why:** The model squeezes or drops words.
- **Do this:** About 3 words a second for a fast talker, 2.5 for a calm one. Add about 1 second to the clip for trimming. 24 words fit in 10 s, and 16 in 7 s.
- **Status:** proven
- **Learned:** 2026-12-22, both ads

### L11. Things in the prompt get drawn as text
- **Cause tags:** `burned-text`
- **What went wrong:** Research warning. No clip had burned-in text with these rules in place.
- **Why:** Quotes, hex codes and numbers look like something to write on screen.
- **Do this:** Follow the text rules in `learning/rules.json`, which the prompt check enforces.
- **Status:** proven
- **Learned:** 2026-12-22, both ads

### L12. Every prompt must stand alone
- **Cause tags:** `missing-context`
- **What went wrong:** Flow keeps nothing between generations.
- **Why:** Each generation starts from only the prompt and the attachments.
- **Do this:** With an approved opening frame attached, keep the words short: one look line per person, one action (P13). With no frame, paste the full character, set and style text. Attach the approved opening frame alone when everyone is already in it; adding character sheets can put a second copy in the shot. Attach the same empty-room picture for every shot in a room.
- **Status:** proven
- **Learned:** 2026-12-22, both ads

### L13. Say what is heard
- **Cause tags:** `unwanted-sound`
- **What went wrong:** Stray sounds appeared after the last word of two clips.
- **Why:** Leftover seconds get filled.
- **Do this:** State SFX, ambience and Music: none. Trim after the last word.
- **Status:** proven
- **Learned:** 2026-12-22, ad 1

### L14. Blocked as third-party content
- **Cause tags:** `blocked-third-party`
- **What went wrong:** A mascot bottle strutting along a foot was refused as third-party content. The prompt had no brand names.
- **Why:** Unknown. Perhaps it resembled an existing character.
- **Do this:** Never use studio or character names. If an original shot is refused, use the approved picture with a slow zoom, or animate it in another tool with the client's OK. Don't keep resending or reword it to get around the filter.
- **Free way out that worked:** a moving close-up of the prop, cropped from the approved 2K picture with the speaker's mouth out of frame, and the line added as voice. Ad 3 had 3 of 16 clips refused with unbranded jars, while a near-identical shot passed, so plan for some refusals.
- **Status:** proven for the close-up, cause still unknown
- **Learned:** 2026-12-24, ad 2, 1 block; ad 3, 3 blocks

## Voice

### L18. Robotic or wrong voice
- **Cause tags:** `voice-robotic`, `voice-wrong`
- **What went wrong:** Flow's voice was too high. Pitch-shifting it sounded robotic, and a stock effect sounded cheap.
- **Why:** Pitch-shifting damages the voice.
- **Do this:** Use Flow's voice as a timing guide only, then replace it in ElevenLabs. Steps in `references/voice.md`. Let the client pick the voice by ear from two tests on real lines.
- **Status:** proven
- **Learned:** 2026-12-23, both ads

### L19. The new voice copies the old stop-start rhythm
- **Cause tags:** `voice-pauses`
- **What went wrong:** The offer sounded robotic even with a new voice.
- **Why:** Voice Changer keeps the original timing, including Flow's odd pauses.
- **Do this:** For key lines (the offer, the brand name), generate a fresh read from text, then cut the picture to it: use the take's mouth movements that match, and hide joins under a cutaway.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2

### L20. Words lose their first sound
- **Cause tags:** `cut-too-tight`
- **What went wrong:** "Watery" and "Glide" lost their first consonant.
- **Why:** Cuts were placed at the speech recognizer's times, which run late.
- **Do this:** Cut in measured silence, with about 0.05 s before the first sound. Then transcribe the finished voice track and compare it with the script.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2

### L32. A new line doesn't sound like the same person
- **Cause tags:** `voice-mismatch`
- **What went wrong:** A character's end line, made later with a "TV commercial" direction, used the same voice but did not sound like her other lines.
- **Why:** The strong direction pushed her pitch to about 300 Hz, against about 245 in the rest of the ad.
- **Do this:** In the same generation, give two of the character's existing lines first with their original direction, then the new line. Keep only the new line. Before showing it, compare its pitch range with her other lines. Use a strong direction only when a different read is wanted.
- **Status:** proven
- **Learned:** 2026-12-24, ad 3, 1 retake

### L28. The voice or the lips repeat words
- **Cause tags:** `repeated-words`, `wrong-words`, `mute-lips`
- **What went wrong:** Three takes said words twice, such as "you have 90 days, 90 days to get your money back". In one edit the repeat was removed from the sound only, so his lips moved in silence and the client said the video goes mute.
- **Why:** The line was shorter than the clip, so the model filled the time.
- **Do this:** Compare the words of every talking take with the script before editing (`scripts/check_clip.py`). A repeat can be cut for free: remove sound AND picture together, starting and stopping where mouth, hand and product match. Then look at the lips in every pause of the finished video. Retake only if no frames match.
- **Status:** proven for the free fix
- **Learned:** 2026-12-30, two ads and five UGC videos

## Edit

### L51. A new voice that doesn't fit the lips or the room
- **Cause tags:** `lip-sync-edit`, `voice-too-clean`
- **What went wrong:** A fresh read of the script ran faster than the mouth, and the lips looked wrong. The replacement voices also sounded too crisp for a phone in a bedroom.
- **Why:** The picture was cut to a voice with another rhythm. Studio sound has no room in it.
- **Do this:** Cut the picture first, then run the clips' own speech through Voice Changer in one go, so the new voice keeps the timing. Add a light echo that fits the room. Let the client choose each voice from its preview before anything is generated. Steps in `references/voice.md`.
- **Status:** proven for timing, measured within about 30 ms on five videos
- **Learned:** 2026-12-30, five UGC videos

### L21. Music too loud, or a hard switch between two songs
- **Cause tags:** `music-loud`, `music-switch`
- **What went wrong:** Music covered the voice. A slow piano stopped dead and a guitar burst in mid-song.
- **Why:** Levels were set by numbers, and the second song started in its middle.
- **Do this:** Start with music about 21 dB under the voice and go down before going up. One song is safest. If two: finish the first phrase, fade it out over about 2 s, start the second from its real beginning and let it build, and check that keys and tempo fit.
- **Status:** proven
- **Learned:** 2026-12-24, both ads

### L22. A cut feels unnatural
- **Cause tags:** `hard-cut`
- **What went wrong:** A cut landed on the last syllable, and the next person appeared with half-shut eyes, already about to talk.
- **Why:** There was no breath between two speakers in two places.
- **Do this:** Hold the reaction for a few frames, bridge with something in the scene (a sun flare), and start the next clip on open eyes and a smile. Keep the music playing through the cut. About half a second is enough. Look at the exact frames on both sides of every cut.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2

### L50. Punch-ins, whips and warps ruined a simple UGC video
- **Cause tags:** `ugc-overedited`, `hard-cut`
- **What went wrong:** Three edits were rejected in a row: jumpy cuts, then warped joins, then punch-ins that went "up and down like a heartbeat".
- **Why:** The ad-pace rules were used on a video that should look like someone's phone. "Get creative" was read as a request for effects.
- **Do this:** For UGC keep one steady frame from start to end. Play each clip as a whole take at its natural speed, and cut only where a line ends. No zooms, whips, warps, morphs, speed changes or light effects. Shorten long pauses only where the frames match. Build it with `scripts/clean_cut.py`. If the client asks for more, show it on one video first.
- **Status:** proven: after this version the client only asked for one fault to be fixed
- **Learned:** 2026-12-30, five UGC videos, three rejected edits

### L23. Zooms do nothing in CapCut
- **Cause tags:** `capcut-file`
- **What went wrong:** Slow zooms written into the project file did not move.
- **Why:** This version ignores UNIFORM_SCALE. It needs KFTypeScaleX and KFTypeScaleY.
- **Do this:** Use `scripts/capcut.py`, which writes the right ones. Only edit with CapCut fully closed, back up first, then reopen and look at real frames.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2, CapCut 10.1

### L24. Clips sag, or have silent gaps
- **Cause tags:** `pacing`
- **What went wrong:** A first cut ran 54.7 s and the finished one 47.5 s with the same words. UGC clips began speaking 0.15 to 1 s in, and some paused over 1 s between sentences.
- **Why:** The model spreads a short line over the whole clip, and dead air was left around lines.
- **Do this:** In the prompt add how the line is said, plus "starts speaking at the very first moment of the shot and leaves no long silent gaps". It helps but doesn't remove the gaps, so cut them. Ads with cutaways: cut silence over about 0.25 s and punch in when a shot passes 3 to 4 s. Simple UGC: follow L50 and only shorten pauses over about 0.7 s, where `scripts/clean_cut.py joins` finds matching frames.
- **Status:** proven
- **Learned:** 2026-12-30, ad 2 and five UGC videos

### L25. A new caption font looks smaller at the same size
- **Cause tags:** `caption-style`
- **What went wrong:** Poppins at size 14 looked about 30% smaller than the old font.
- **Why:** Font sizes are not comparable between fonts.
- **Do this:** Match by eye on a frame. Poppins Bold 17 equals Arial Black 14. Check that the longest caption fits.
- **It came back in ad 3:** a very wide font ran off the screen in CapCut though the preview looked fine, because the preview guessed the scale. Measured in CapCut 10.1: one size unit is about 4.5 px of font size on a 720 px wide frame. Measure the longest line at that scale and keep it under about 80% of the width. Condensed bold fonts leave the most room.
- **Status:** proven
- **Learned:** 2026-12-23, ad 1; 2026-12-24, ad 3

## Working in the browser

### L26. Credits wasted by a page that changed
- **Cause tags:** `queue-mistake`
- **What went wrong:** 21 credits went on one clip with the wrong line and one without its picture, because the page changed while clips were being queued. ElevenLabs settings also reset by themselves.
- **Why:** The click happened without rechecking the form.
- **Do this:** Before each paid click, read back four things from the page: the prompt's first and last words, the attached picture, length and resolution, and the credit price. See `references/browser.md`.
- **Status:** proven
- **Learned:** 2026-12-24, ad 2

### L33. Select-all and Delete can bin the whole project
- **Cause tags:** `queue-mistake`
- **What went wrong:** Ctrl+A and Delete were meant to clear a text box, but the page had gone back to the project, so five pictures went to the bin. A check right after still listed them.
- **Why:** In Flow's project view those keys select and bin every item, and the list on screen updates late.
- **Do this:** Clear a prompt with its own X button. Before any key press, check the page address. If items go missing, open the bin and use Restore all.
- **Status:** proven for the restore
- **Learned:** 2026-12-26, Variation 1 remake

## Working with the client

### L27. Change only what was asked
- **Cause tags:** `unasked-change`
- **What went wrong:** A size fix meant for one picture was spread to three, and a wrong guess at the cause of a hard edge started a repair nobody wanted.
- **Why:** Fixing by assumption.
- **Do this:** Fix the named item only. List other things you noticed as suggestions. If something looks wrong, check it is a fault and not the style of the reference.
- **Status:** proven
- **Learned:** 2026-12-24, both ads

### L34. Voice Changer can swap a consonant

- **Cause tags:** `voice`
- **What went wrong:** The new voice said "sailing" where the clip said "failing", with perfect timing.
- **Why:** The hiss of an f can be rebuilt as an s when the pitch drops a lot.
- **Do this:** Treat every "changed" word from compare_voice.py as real until two recognizer models agree. Redo only that line, twice in one file, and splice it in at the same time.
- **Status:** proven
- **Learned:** 2026-12-26, male doctor ad

### L35. Colors change or the stills look pasted on in CapCut
- **Cause tags:** `edit`, `export-color`
- **What went wrong:** CapCut exports came out about 20% darker and stronger in color than the files, in two jobs. Three sticks pasted on an empty table looked like a cutout.
- **Why:** Not known. The project had no filter, effect or adjustment, and both files carried the same color tags. The cutout look came from a missing contact shadow.
- **Do this:** Run `python scripts/clean_cut.py check export.mp4 cut.mp4` on every export. If a video needs nothing CapCut adds, deliver the direct render instead. Otherwise correct for the shift before showing it. For a group of products use one real photo and extend its wall to 9:16.
- **Status:** proven for the direct render, cause still open
- **Learned:** 2026-12-30, male doctor ad and five UGC videos

### L36. The corner host's hair and arms look badly cut out

- **Cause tags:** `cutout`
- **What went wrong:** The client called the masking very poor. Bits of wall stayed in the hair, and in close-up clips his arm ended in a straight line in the middle of the screen.
- **Why:** The first cutout was a hard shape that was only blurred. In the close-ups the clip's own frame had cropped his arm, and that side faced the middle of the screen. Whole-video checks were too small to show either fault.
- **Do this:** Use `python scripts/cutout.py` with `--body` and a wider clip of the same person and pose. Before showing the edit, zoom in on the hair, both arms and the waist over a dark and a bright background, once per cutout. When writing prompts, ask for corner-host clips wide enough to show both elbows.
- **Status:** trial
- **Learned:** 2026-12-26, male doctor ad. The exports looked clean in close-up checks; the client hasn't confirmed them yet

### L37. Paid credits spent on something with a free route

- **Cause tags:** `unapproved-spend`
- **What went wrong:** Music was generated for 1,800 voice credits after only announcing the price, not getting a yes.
- **Why:** Naming a cost was treated as permission, and the free CapCut library wasn't offered first.
- **Do this:** Offer the free route first. If paid is better, state the cost and wait for a clear yes to that amount.
- **Status:** proven
- **Learned:** 2026-12-26, male doctor ad

### L38. Flow blocks a harmless 3D character shot

- **Cause tags:** `safety-block`
- **What went wrong:** A cartoon heel was blocked twice as sexual content, the second time with no liquid in the picture. An older woman in bed was blocked as a minor. The pictures themselves had been made without trouble.
- **Why:** For the heel it was most likely the start picture, a tall smooth close-up: new wording and a cleaner picture both failed. For the older woman it was the wording, which never gave her age.
- **Do this:** Start from a frame of a clip Flow already accepted, with the full proven description. State true ages and relationships for people. Both passed on the first try this way. If it is still blocked, use an approved clip or a slow zoom on the picture with a voiceover.
- **Status:** trial
- **Learned:** 2026-12-27, new hooks for ads 2 and 3

### L39. Batch export: locked clips, quiet versions, lost focus

- **Cause tags:** `edit-export`
- **What went wrong:** A clip made inside CapCut would not play in a new project. Two ads exported 4 to 5 dB quieter than the third. Export clicks stopped whenever the client used another window.
- **Why:** CapCut locks its own AI clips to a copy of the original project. Each ad's voice level was set separately. Screen clicks only work while CapCut is in front.
- **Do this:** Build versions by copying the whole original project. Measure loudness on every export and match them before delivery. Bring CapCut to the front before each export, keep it on the client's spare screen, and get view access to their other open windows so they stay visible.
- **Status:** trial
- **Learned:** 2026-12-27, nine-ad export

### L42. A tilted head made her tilt and turn the product too

- **Cause tags:** `product-mechanics`
- **What went wrong:** The prompt said to tilt her head toward the product and keep it still. She tilted and turned the stick for about a second, the small print scrambled in the whole clip, and the old label tool squeezed the label to 79% of its width.
- **Why:** Moving the head toward the product invites the hand to move. The old tool was allowed to stretch the label to make it fit.
- **Do this:** In a product hold, let only the eyes and smile move and leave the head and hand still. Use P14: the retake passed first time. Then run `labellock.py`, with the word `round` for a tube or stick that turns. It was rebuilt to work the movement out from the picture's edges instead of trying positions: about 4 times faster, and it follows a turn the older version missed. After a turn of more than about 20 degrees a thin strip of old print still shows at the side, so cut that second out.
- **Status:** trial
- **Learned:** 2026-12-29, first clip made from a true-size picture

### L44. A talking video where the product never leaves the hand
- **Cause tags:** `ugc-static-product`
- **What went wrong:** The first plan had the presenter holding the product from the first frame to the last. The client said no real creator opens that way.
- **Why:** Every clip started from one finished picture, which already had the product in it.
- **Do this:** Make a picture set per presenter: A talking with empty hands, B holding the product, C using it or the skin close up. Start each clip from the picture its line needs and join them with plain cuts at line ends. The product comes in on the line that names it. Ask before planning cutaways to anything else.
- **Status:** proven
- **Learned:** 2026-12-30, five UGC videos. Replaces matching start and end pictures for hidden joins, which locked the camera and cost more planning

### L45. Presenters look like AI, or all have the same face
- **Cause tags:** `presenter-stiff`, `same-face`, `plastic-skin`
- **What went wrong:** One presenter stared with a blank face and wore clothes that didn't suit her age. Then five presenters of different ages came out with the same face and nose.
- **Why:** The prompts listed skin flaws or changed hair and room, but gave no nose, jaw, eyes, mouth or mood. The model filled the gaps with its usual face. Words such as photorealistic, 8K and flawless likely push toward plastic skin.
- **Do this:** Use P16. Face first: background, face shape, nose, eyes, brows, mouth and teeth, skin marks. Then one mood that fits this person and this line, caught mid-word. Give each person another expression, head position, camera height, room and clothing color. Avoid a full grimace or shut eyes, because the clip starts on this picture; change only the expression with an edit if the face is right. Put a batch side by side and ask if they could be siblings. Ask the client who should be cast before making them.
- **Status:** proven: the client approved the five faces and all five videos were made from them
- **Learned:** 2026-12-30, five UGC presenters
