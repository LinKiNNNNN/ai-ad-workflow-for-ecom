# Voice

Flow's own voices drift between clips and can sound off, so use them for lip movement and timing, then replace them. Checked in ElevenLabs in December 2026.

## Which way to replace a voice

| Line | Method | Why |
|---|---|---|
| On camera, and every simple UGC video | Voice Changer on the clips' own speech | Keeps the timing, so the lips still match |
| Voiceover, nobody talking on screen | Text to Speech, one read of the whole voiceover | Same tone all through, natural pauses |
| Offer, brand name, or any line that sounds stop-start, in an ad with cutaways | Fresh Text to Speech, then cut the picture to it | Voice Changer copies the bad pauses (L19). In a full-screen talking video a fresh read breaks the lips (L51) |
| The client insists on a voice with another rhythm | CapCut lip sync on the finished video | Worked once: 50 CapCut credits for 26 s, voice stayed in place. The client has not judged how it looks (trial) |

## Steps

1. **Choose the voice.** Voice Design with P10 in `learning/proven-prompts.md`, or a library voice. Make short tests on two of the ad's real lines and let the client pick by ear. Get the exact voice name. If the client can use the voice site, open its library for them and let them preview there first: paid test takes nobody asked for waste credits. Read the voice's label against the character and say so before generating when it clashes (a voice tagged seductive made a dry wife sound wrong, ad 3).
2. **Prepare one file.** For simple UGC, cut the picture first: `scripts/clean_cut.py build` writes the guide sound to upload. Otherwise put every on-camera line in one WAV at its exact place in the ad, or all lines of one speaker in a row. One generation costs less effort and keeps one tone. Different characters go in different files.
3. **Voice Changer settings that kept the lips matched:** accent at the voice's own 100%, melody 75%, cadence 0%, expressive off, background-noise removal off. Settings and voice filters can reset by themselves, so read them back before each paid click. Read the credit balance before and after: a try that seemed stuck was still charged.
4. **Text to Speech:** paste the script word for word, with the phonetic spelling only for the brand name. One generation can return two takes for one charge; keep both.
5. **Check:** `python scripts/compare_voice.py original.wav new.mp3`. A steady delay of about 30 ms is normal; trim it off the start. A delay that varies means the lips will drift. All words must match.
6. **Assemble:** simple UGC: `python scripts/clean_cut.py finish cut.mp4 voice.mp3 final.mp4 --room small`, which lines the voice up, adds the echo of a normal room (`tiled` for a bathroom or garage) and sets the loudness. Other ads: cut in real silence, keep about 0.05 s before the first sound (L20), and match loudness between speakers. About -15 LUFS with peaks under -1.5 dB worked.
7. **Check the finished track** against the script with `python scripts/check_clip.py`, or build captions from it, which reports any different word.
8. Mute the sound of every clip, except effects you want to keep.

**Tone.** If the client has a tone guide, read it before writing any delivery. Turn scores and words-per-minute into plain words, such as "dry and knowing, slower", because Flow and ElevenLabs don't use the numbers.

Claude can measure timing, words and pitch but can't judge tone. Say so, and ask the client to listen once.

## Rights

A voice needs a plan that allows commercial use. In December 2026 ElevenLabs' free plan did not include it, and Starter upwards did. ElevenLabs' help page (read 24 December 2026) says audio made outside a paid subscription stays non-commercial even after subscribing, and audio made while subscribed stays usable after cancelling. So check the plan before the first voice or sound effect is made, not before the ad runs. Never clone a real person's voice without their written consent.
