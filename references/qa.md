## 7. A fourteen-point QA pass and a fix table save the most credits

**Start with the tool:** `python scripts/check_clip.py clip.mp4 --line "Exact line" --sheet sheet.jpg`. Then open the sheet and check the frames below. Mistakes seen on real ads, with fixes, are in `learning/lessons.md`; this table is the wider research.

**Any shot with the product:** `python scripts/product_check.py clip.mp4 --label approved-still.jpg --box x0 y0 x1 y1 --sheet sheet.jpg`. It sweeps the clip for size, shape and label. `python scripts/color_check.py host.mp4 cutaway.mp4` finds cutaways that are too warm, bright or strong. Both flag what to look at; you decide.

**Retake or keep?** Full-screen talking shots must be perfect. In a corner, under a cutaway or in a one-second shot, trim or hide the fault for free. After two failed takes, fix the opening picture instead of paying for a third.

Quality is the strongest trust lever available: NIQ found low-quality AI visuals raised cognitive load, and the safest policy is to discard any take with artifacts rather than ship "good enough" ([NIQ](https://nielseniq.com/global/en/news-center/2024/niq-research-uncovers-hidden-consumer-attitudes-toward-ai-generated-ads/)). Run this pass on every candidate take and again on the assembled cut.

| Check | Pass when |
|---|---|
| Identity | Face, hair, proportions and wardrobe match the references |
| Product | Shape, colors, cap, number of parts and label match the approved still in every frame; within 10% of true size against the hand; no invented text |
| Product moves | Cap, twist and glide match the motion card: right part turns, right distance, label doesn't spin, nothing appears on the skin that the real product doesn't leave |
| Hands | Correct fingers, believable grip, label not occluded |
| Text | No subtitles, pseudo-letters, signs or watermarks |
| Speech | Right mouth for each line, every word complete, nothing cut mid-word |
| Lips | No mouthing of words that are not in the sound, in every pause; nothing said twice |
| Voice | Same voice as the previous clip; listen at every join |
| Sound bed | No unrequested music or laugh track; SFX land on actions |
| Physics | No melting, multiplying figures or liquids passing through the product |
| Continuity | Opening matches the previous final frame; screen direction and light hold |
| Claims | Every spoken and on-screen claim matches approved copy |
| Platform | Message by 3 s, key elements outside the bottom 35% on 9:16 |
| Disclosure | Label burned in with New York and California wording; platform toggles set |
| Endorsement | No AI person, voice or mascot claims to use, like or benefit from the product |
| Demonstration | Every product result shown is real footage |

| Failure | Likely cause | Fix |
|---|---|---|
| Burned-in subtitles | Quoted speech, no text policy | Colon dialogue, text policy top and bottom, one edit turn to remove, regenerate ([Vertex best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)) |
| Stray text such as "3500K" | Color temperatures, hex codes, bracketed labels in the prompt | Plain-word lighting and colors ([google-flow-scripting](https://github.com/agbelemi/google-flow-scripting-skill)) |
| Music or laugh track appears | Background audio left unspecified | Describe the ambience and write "Music: none" ([Replicate](https://replicate.com/blog/using-and-prompting-veo-3)) |
| Rushed or clipped dialogue | Too many words for the clip | About 2.5 words per second; split at sentence ends ([novoads](https://github.com/novoads/agent-skills/blob/main/shared/skills/gemini-omni-flash/prompting/guide.md)) |
| Wrong mouth speaks | Untagged lines, similar voices | Name and visual tag per line; contrast voices; one speaker per clip |
| Identity drift | Prompt re-describes the reference differently | Let references carry looks; paste identical blocks |
| Character re-invented | Entered mid-shot or left frame | Put them in the start frame ([AI Vidia](https://ai-vidia.com/insights/pixar-style-ads)) |
| Warped label | Big rotation or fast move | Turns of 10-25 degrees, slow push-ins, composite the label in post ([Imaginary](https://www.imaginary.app/blog/product-video-consistency-in-veo3gen-the-hero-frame-anchor-workflow-for-clean-ad)) |
| Liquid passes through product | Peak-motion physics | Slower motion, keep liquid behind the product, pick takes carefully ([MotionPromptLab](https://motionpromptlab.com/veo-product-splash/)) |
| 3D drifts photoreal | Weak style anchor | Strengthen render words, "not photorealistic", attach a 3D style frame |
| Unwanted cuts or zooms | Camera unspecified during speech | "Locked off" or "one continuous shot, no cuts" ([The AI Filmmaker](https://theaifilmmaker.substack.com/p/testing-the-limits-of-ai-video-with)) |
| Muddled action | Several events in one prompt | One focused moment per shot ([Vertex best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)) |
| Extended clip drifts, edits refuse | Extend compounds errors and blocks insert, remove and camera edits | Edit first, extend last, or cut separate shots ([Flow Help: edit](https://support.google.com/flow/answer/16935718?hl=en)) |
| False celebrity block | Photoreal face filter | Adjust the face, use a stylized design, or film for real ([Google AI forum](https://discuss.ai.google.dev/t/request-allowlist-for-veo-3-1-reference-images-ai-generated-character-blocked-as-celebrity-support-code-15236754/191733.md)) |
| Ungradeable footage | Weather or heavy look baked in | Generate clean, add weather and grade in post ([Google Think: KPN](https://business.google.com/en-all/think/ai-excellence/kpn-veo-ai-video-ad/)) |
| Credits run out mid-project | Drafting at 720p, no storyboard gate | 360p drafts, approved stills first, one variable per retry |

### Final check of the finished ad

Run this on the exported file, not the preview. At most three rounds, to protect time and credits.

1. **Every cut:** look about 1.5 s either side for a flash, jump, frozen picture, hidden caption or audio click. Also the first and last 2 s. A frozen face over 0.2 s is a fault.
2. **Hook alone:** judge the first 3 s as its own pass or fail.
3. **Fresh eyes:** whoever made the ad misses its faults. Give a reviewer that hasn't seen the work only the video, the approved script and the client's own words, never your reasons. Ask for faults with times, ranked, then the three best fixes. On the next version, mark each fault FIXED, PARTLY or STILL PRESENT and end with SHIP or ONE MORE PASS. In Claude Code a new agent can do this; it uses extra tokens, so offer it for the final cut only. Idea from [motion-video-kit](https://github.com/echris6/motion-video-kit/blob/HEAD/business-motion-film/references/critic-prompts.md) (MIT).
4. **Colors and frames survived:** `python scripts/clean_cut.py check export.mp4 cut.mp4`. Do it on the export, because CapCut changed the colors of finished files twice (L35).
5. **Sound survived:** check in the export that each effect can be heard and the end card is not much quieter than the speech.

### Pilot gate: how a recipe becomes an SOP

1. Pick one format and one non-health product fact you can prove.
2. Generate the two hardest shots first, usually dialogue and product in hand, with five 360p takes each.
3. Log model, date, exact prompt, credits, minutes spent, and pass or fail on each check above.
4. Pass the recipe if at least one take in five clears every check on both shots. Otherwise change one variable and repeat once, then drop the format.
5. Finish one full ad, get the script and labels approved, and replace the hour estimates in Section 6 with your own.
6. Record the version and date. Re-test when Google changes the model.

The one-in-five threshold is a starting point chosen to match the credit budget, not an industry standard.
