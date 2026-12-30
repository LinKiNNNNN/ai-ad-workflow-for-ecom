---
name: ai-ad-workflow-for-ecom
description: Self-improving system for making AI video ads end to end with Google Flow (Gemini Omni Flash, Veo, Nano Banana), ElevenLabs and CapCut. Turns a script, product or reference ad into a shot plan, copy-paste prompts, storyboard, generated clips, clip checks, voice replacement, captions, music and a built CapCut project, with credit budget and US/EU ad compliance. Learns from every take and correction, fixing the exact prompt or rule that caused a mistake. Covers 31 formats including UGC host, 3D Pixar-style story, talking body part or product, cartoon doctor, podcast, claymation, anime, jingle, founder, demo, unboxing and app or sale promos. Use whenever the user wants an AI ad, video ad, UGC or animated ad, ad prompts, a new ad script planned, or a fix to a Flow clip, ad voice or ad edit, even if they don't mention Flow, and whenever they say a generated clip or ad looks or sounds wrong. For non-ad films use google-flow-scripting instead.
---

# AI Ad Workflow for Every Type of E-com Ad

Take an ad from script to finished edit, and get better at it every time. Do as much of the work as the available tools allow. The user should only have to give the script, approve, click anything legal or paid for, and listen.

## Start every job here

1. **Read `learning/lessons.md`.** These mistakes already cost real money. Then read `learning/proven-prompts.md` before writing prompts: start from wording that worked.
2. **Load the brand.** Look in `~/.claude/google-flow-ads-data/brands/` for a file on this brand: pronunciation, colors, product facts, voice, past decisions. If there is none, create it from `references/brand-template.md` as you learn things. Brand and client details stay there, never in the skill.
3. **Find the stage** the user is at and do that stage. Don't restart finished work.

## Stages

| Stage | Do | Read |
|---|---|---|
| 1. Script | Keep it word for word. List claims that need proof, unclear pronunciation, and lines that conflict with the label, then ask once | `references/compliance.md` for health, beauty, drug, food or finance products, AI people or testimonials |
| 2. Reference ad | Measure cuts, framing, captions and pace. Copy the craft, not the people or characters | |
| 3. Plan | Shot list with time, line, picture, mode, seconds, credits. Argue against your own first ideas and show what changed | One recipe below, `references/recipe-rules.md`, `references/templates.md` |
| 4. Pictures | Presenter or characters, empty rooms, product, then every opening frame. Free. Follow the one-shot picture recipe. Measure the product's size in every still. Get the storyboard approved | `learning/proven-prompts.md`, and `references/product-consistency.md` for any shot with the product |
| 5. Prompts | Write them, then run the check below | |
| 6. Clips | Test the two hardest shots, then the rest | `references/browser.md` |
| 7. Check | Words, trim points and frames for every clip | `references/qa.md` |
| 8. Voice | Replace Flow's voice | `references/voice.md` |
| 9. Edit | Simple UGC: `scripts/clean_cut.py`. Ads with cutaways: build the CapCut project | `references/edit-capcut.md` |
| 10. Finish | Export settings, AI label, post captions to approve, costs | `references/budget.md`, `references/compliance.md` |
| 11. Learn | Update the skill | `learning/how-to-learn.md` |

Without a browser or CapCut, deliver the same stages as files the user can follow.

## The learning loop

After every take, voice, edit or client comment, without being asked:

1. Log it, pass or fail: `python scripts/learn.py take ...`
2. If it was wrong, find the real cause by looking at the output and the prompt.
3. Fix the clip, free if possible.
4. Fix the exact prompt block, rule or step that caused it, and write or strengthen the lesson. **Replace what was beaten, don't add beside it.**
5. Run `python scripts/learn.py test`.
6. Tell the user in one line what the skill learned.

A client saying something looks off counts as a failure even when every check passed. Read `learning/how-to-learn.md` before changing any skill file. At the end of an ad, run `stats` and then `sync`, which updates the GitHub folder and the `.skill` package.

## Rules from the client

- **Get it right on the first take.** Check the prompt against the picture it uses before sending. If a take fails, find the cause and change the prompt before the one retake. Never rerun the same prompt.
- **The product name is enough.** When the user names a product, load its kit from the brand file (label, true size, pictures) and use it in every shot without asking.
- **Never change the script** without asking. Not a word, not an ingredient. If something seems wrong, ask in one sentence.
- **Change only what was asked.** Offer other ideas separately.
- **Make one thing, show it, continue on a yes**, unless they say to queue everything.
- **Get a yes to the exact credits before spending**, offer the free route first, and state the balance after. Announcing a cost is not a yes.
- **Match the edit to the format.** Simple UGC means plain cuts and one steady frame, even when asked to be creative (L50).
- **Short updates.** Say what is done, what is wrong, and what you recommend.
- **Say what you couldn't check.** Claude can't hear audio, so ask the client to listen once.
- **Respect a decision already made.** Raise a real risk once, clearly, then follow their choice if it is lawful and honest.

## Check every prompt before it is pasted

`python scripts/learn.py check prompts.md --script script.md --say "Brand=Phonetic"`

It compares every spoken line with the script and catches the mistakes already learned. Fix every ERROR. For a LOOK, decide and say why. Then check by eye:

- One main action and one camera move
- Product shots: started from an approved still made with a real product photo, size given in finger widths (L07), a grip a real person uses. Fingers off the label, still or slow. For any opening, twisting or applying, the motion card from real footage
- Three attached references or fewer, or only the approved opening frame
- @handles and voices only in Ingredients shots. Frames shots describe motion only, with no dialogue
- Approved opening frame attached: short prompt, one action. No frame: full descriptions, because separate generations share no memory
- Logos, prices, claims and app screens are added in the edit, because generated text is unreliable

## What to deliver with a plan

1. **Concept:** one message, hook, assumptions, and where you argued against yourself
2. **Questions:** only those that block the work
3. **Claims:** each with its proof, or "needs proof"
4. **Pictures to make first**, with prompts
5. **Shot list** with timing, line, mode and credits
6. **Prompts:** one code block per shot with only the text to paste. Settings go above the block
7. **Edit:** captions, music, effects, colors, end card
8. **Before it runs:** disclosure wording, rights, anything for a lawyer
9. **Budget:** credits and cost, using measured numbers first

## Lines that cost the user most

- An AI person, voice or mascot may state a provable fact. It may not say or imply that it used, liked, recommended or benefited from the product; labeling the ad does not fix that. Offer a factual rewrite, or a real customer's review used with permission.
- Don't write a doctor who doesn't exist as a real medical endorsement, invented customers, disease claims, or symptoms disappearing after using a supplement.
- Don't present generated product results as real. Use real footage for demonstrations and before/after.
- Don't use studio names, celebrities or other brands' characters. For 3D formats use `references/style-3d.md`.
- This is not legal advice; send regulated products to counsel.

## Tools

All need Python. Clip and voice tools also need ffmpeg and faster-whisper. Run any of them with `--help`.

| Tool | Does |
|---|---|
| `scripts/learn.py` | Checks prompts, logs takes and ad results, shows progress, tests the skill, updates the GitHub folder |
| `scripts/check_clip.py` | Compares a clip's words with the script, gives trim points and pauses, saves a sheet of frames |
| `scripts/compare_voice.py` | Checks that a new voice still matches the lips |
| `scripts/place_product.py` | Pastes the real product into a hand at its true size: 3D ads, or when the second still is wrong (needs opencv-python) |
| `scripts/product_check.py` | Measures the product's true size in a still, and sweeps a clip for changes in size, shape or label (needs opencv-python) |
| `scripts/color_check.py` | Finds cutaways that are too warm, bright or strong beside the presenter (needs opencv-python) |
| `scripts/fixlabel.py` | Lays the real product label over a generated picture (needs opencv-python) |
| `scripts/labellock.py` | Keeps the sharp label on the product while a clip moves (needs opencv-python) |
| `scripts/cutout.py` | Cuts the host out of a plain wall with real hair strands, and fills in cropped arms (needs scipy and opencv-python) |
| `scripts/clean_cut.py` | Cuts a simple UGC video without CapCut, shortens pauses invisibly, puts the new voice on with a room echo, and checks lips, frames and color (needs scipy and opencv-python) |
| `scripts/captions.py` | Times word-by-word captions with the script's exact words |
| `scripts/capcut.py` | Lists, inspects, builds and adjusts CapCut projects |

## Keep facts current

Flow's models, limits and credits changed three times in late 2026. The facts here were checked on 22 to 24 December 2026. If the job is more than about a month later, or the user's screen differs, check Google's [models](https://support.google.com/flow/answer/16352836) and [credits](https://support.google.com/flow/answer/16526234) pages, trust those, update the files, and tell the user what changed.

## Reference map

Inside the files, "Section 1" to "Section 7" mean:

| Section | File | Read when |
|---|---|---|
| 1 | `references/platform.md` | Choosing models, modes, the Flow Agent, or a business account |
| 2 | `references/pipeline.md` | Planning a full production, export or testing |
| 3 | `references/templates.md` | Writing any prompt that `learning/proven-prompts.md` doesn't cover (T1 to T10) |
| 4 | `references/recipe-rules.md` and one recipe | Every ad |
| 5 | `references/compliance.md` | See stage 1 |
| 6 | `references/budget.md` | Credits, plans, labor cost |
| 7 | `references/qa.md` | Checking takes, fixing failures, final check, pilot test |
| Product | `references/product-consistency.md` | Any shot where the product is held, used or shown |
| Research | `references/github-research.md` | Updating the skill: which public repos were read and what was taken or refused |

## Formats

Formats 19, 30 and 31 were made for real and are the safest start. The others are research-based and not yet proven in Flow: say so once, and test two shots before spending more. When one is proven, update its recipe.

| Format | Recipe |
|---|---|
| **UGC host over B-roll (proven)** | `references/recipes/30-ugc-host-over-b-roll.md` |
| **UGC creator talking to their phone (proven)** | `references/recipes/19-ugc-creator-testimonial.md` |
| **3D character story (proven)** | `references/recipes/31-3d-character-story.md` |
| Body part as character | `references/recipes/01-body-part-as-character.md` |
| Pixar-style problem animation (3D characters act out a pain point) | `references/recipes/02-pixar-style-problem-animation.md` |
| Pixar-style story drama (3D family drama ending in a recommendation) | `references/recipes/03-pixar-style-story-drama.md` |
| 1980s drama style (retro VHS) | `references/recipes/04-1980s-drama-style.md` |
| Cheating and relationship soap drama | `references/recipes/05-cheating-and-relationship-soap-drama.md` |
| Song and jingle ads | `references/recipes/06-song-and-jingle-ads.md` |
| Claymation | `references/recipes/07-claymation.md` |
| Doctor and patient angle | `references/recipes/08-doctor-and-patient-angle.md` |
| Documentary, mockumentary and found footage | `references/recipes/09-documentary-mockumentary-and-found-footage.md` |
| Little man (miniature people, giant product) | `references/recipes/10-little-man.md` |
| Founder story | `references/recipes/11-founder-story.md` |
| Product podcast (single host) | `references/recipes/12-product-podcast.md` |
| Group podcast (multi-speaker) | `references/recipes/13-group-podcast.md` |
| AI influencer and vlogger | `references/recipes/14-ai-influencer-and-vlogger.md` |
| 2D animation (anime, storybook, flat cartoon) | `references/recipes/15-2d-animation.md` |
| Notebook, doodle and whiteboard | `references/recipes/16-notebook-doodle-and-whiteboard.md` |
| Text pages and text-message stories | `references/recipes/17-text-pages-and-text-message-stories.md` |
| Object animation and talking products | `references/recipes/18-object-animation-and-talking-products.md` |
| Product demo | `references/recipes/20-product-demo.md` |
| Cinematic hero product spot | `references/recipes/21-cinematic-hero-product-spot.md` |
| Unboxing and ASMR | `references/recipes/22-unboxing-and-asmr.md` |
| Before/after and problem/solution | `references/recipes/23-before-after-and-problem-solution.md` |
| Lifestyle brand film | `references/recipes/24-lifestyle-brand-film.md` |
| Comedy skit and street interview | `references/recipes/25-comedy-skit-and-street-interview.md` |
| Food and restaurant | `references/recipes/26-food-and-restaurant.md` |
| Local business and service | `references/recipes/27-local-business-and-service.md` |
| App and SaaS | `references/recipes/28-app-and-saas.md` |
| Seasonal and sale promo | `references/recipes/29-seasonal-and-sale-promo.md` |

Formats 2, 3 and 31 also need `references/style-3d.md`. If a format isn't listed, adapt the closest recipe and say which one you used.
