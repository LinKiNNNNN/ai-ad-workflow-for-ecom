## 3. Ten copy-paste templates do most of the prompting work

Structure matters more than syntax. Every Google example is prose, the only JSON-versus-prose number (78% vs 34% first-try success) is self-published without methodology, and duration or fps fields inside a prompt do nothing ([DEV Community](https://dev.to/solo_dev_0101/technical-deep-dive-veo-31-json-prompt-engineering-1p0h); [Morph Studio](https://www.morphstudio.com/article/ai-video-generation-are-json-prompts-really-better-than-natural-language)). Labeled prose blocks give the real benefit, copy-identical identity and product text, and Google's own advice is to paste the entire unchanged character description into every scene ([Vertex best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)). Omni prefers broader, less prescriptive prompts than Veo ([DeepMind guide](https://deepmind.google/models/gemini-omni/prompt-guide/)), so keep the identity, product and constraint blocks and cut frame-by-frame choreography. Omni has **no negative-prompt field**; write "No X" or "Do not X" inside the prompt ([AI Studio Omni](https://aistudio.google.com/docs/omni)). Four wording rules prevent most self-inflicted failures: never refer to other shots ("same as before"), keep hex codes, color temperatures and bracketed labels out of prompts because they can burn in as text (use HEX only in Nano Banana's Recolor tool), use no em dashes, and put the text policy at the top and the constraints at the end ([google-flow-scripting](https://github.com/agbelemi/google-flow-scripting-skill)).

### The dialogue rule of thumb and the subtitle fix

Write speech as `@Name, [voice description], says: [line]` with no quotation marks, and close every prompt with "No subtitles, no captions, no on-screen text." Google documents the colon form as the way to stop the model rendering speech as captions, for both Omni and Veo ([Vertex best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)), and the burned-in subtitle problem is real: MIT Technology Review found Veo 3 adding garbled subtitles even when told not to ([MIT Technology Review](https://www.technologyreview.com/2025/07/15/1120156/googles-generative-video-model-veo-3-has-a-subtitles-problem/amp/)). Switch to quotation marks only if the model skips words or gives a line to the wrong person, and then quote the spoken words alone, because any other quoted phrase may appear on screen ([novoads Omni guide](https://github.com/novoads/agent-skills/blob/main/shared/skills/gemini-omni-flash/prompting/guide.md)). Tag look-alike speakers by a visible trait, keep a second speaker's voice different on at least two of pitch, pace, accent, tone and age, and always describe the background audio, or the model may add music or a laugh track ([veo3ai two-character guide](https://www.veo3ai.io/blog/veo-3-two-character-dialogue-guide-2026); [Replicate](https://replicate.com/blog/using-and-prompting-veo-3)). If subtitles still appear, spend one edit turn on "Remove all subtitles and on-screen text. Keep everything else the same." before any Extend; if that fails, regenerate with the closing line repeated, and as a last resort cover the area with your own caption track.

**T1. Brand bible.** Keep it in a doc; paste blocks word for word, never paraphrased, because small wording changes such as adding "wearing glasses" break consistency ([Dinsmore](https://alejandrodinsmore.substack.com/p/deep-dive-veo-3-i-spent-400-testing)).

```text
ONE MESSAGE: [the single benefit this ad proves]
STYLE BLOCK: [format first, e.g. "Vertical 9:16 smartphone selfie video" or "Stylized 3D animated feature-film render"], [named light sources], [palette in plain color names], [lens and depth of field], [texture or grain]. [What it is not, e.g. "Not animated, not CGI-looking."]
PRODUCT LOCK: @HeroProduct matches the reference exactly: same shape, proportions, colors, cap and label layout. Do not invent, replace or alter any text, logo or marking.
CHARACTER BLOCK: @Name: [age], [build], [hair], [one face detail], [every wardrobe item with color], [one signature gesture]. Voice: [gender, age, pitch, pace, accent, attitude].
SET ANCHOR: @SetName: [fixed layout object by object, where people stand, main light source and direction].
TEXT POLICY: No subtitles, no captions, no on-screen text, no watermarks.
AUDIO POLICY: [e.g. "Natural room sound only. Music: none."]
```

**T2. Character reference sheet (Nano Banana 3).** For a real person, attach consented photos and add "Use the attached photos as the exact likeness."

```text
Create one character turnaround reference sheet on a plain light-grey background. No text, no labels, no logos anywhere in the image.
REFERENCE HANDLE: @Name
Show the same character at the same scale in four full-body views: front, three-quarter, side profile and back, neutral standing pose, plus two head-and-shoulders close-ups, one neutral and one smiling.
[CHARACTER BLOCK]
[STYLE BLOCK with all motion words removed]
Keep face, hair, proportions, wardrobe and colors identical in every view. Hands empty, no props.
```

**T3. Product hero frame (Nano Banana 3).** Attach 2-4 real product photos; afterwards use Extract for a transparent cut-out and Recolor to match brand HEX values.

```text
Using the attached product photos as the exact reference, create a clean hero product image: @HeroProduct centered, label facing camera, turned about 15 degrees to a three-quarter angle, on a light-grey seamless background. One soft key light from the upper left with gentle fill, matte finish, soft controlled highlights, no props, no hands, no reflections over the label. Keep shape, proportions, colors, cap and label layout exactly as in the photos. Do not add, change or invent any text.
```

**T4. Set plate (Nano Banana 3).**

```text
Environment reference for @SetName, wide establishing view, no people, no text.
[SET ANCHOR]
Lighting: [named sources and direction in plain words].
[STYLE BLOCK with all motion words removed]
```

**T5. Storyboard contact sheet (Nano Banana 3), condensed from the google-flow-scripting playbook.**

```text
GENERATE THE STORYBOARD IMAGE NOW. Do not write a plan, explanation or question.
Create exactly ONE storyboard contact sheet with exactly [2/3/4] still panels in a clean [2x1/3x1/2x2] grid, read left to right, top to bottom. Do not add panels or invent actions.
No text, captions, numbers or watermarks anywhere.
REFERENCES: @Name, @HeroProduct, @SetName. Match them exactly; do not redesign faces, wardrobe, product or set.
All panels are moments from one continuous [N]-second shot: same faces, wardrobe, props, layout, screen direction, lighting and style.
STYLE: [STYLE BLOCK, still version]. Each panel is a [9:16/16:9] composition.
CAMERA PLAN FOR THE SHOT: [one move across the whole shot].
PANEL A, opening: [framing]. [opening state].
PANEL B: [framing]. [one authored change].
PANEL [LAST], final handoff frame: [framing]. [exact final state, worded as in the video prompt].
FORBIDDEN: changed faces, changed wardrobe, damaged or altered product, extra people, duplicate subjects, text, logos.
Return only the finished image.
```

**T6. Shot prompt (Omni Ingredients), the workhorse.** Fill once per shot; trim lines Omni doesn't need.

```text
No subtitles, no captions, no on-screen text.
One continuous [N]-second shot. [STYLE BLOCK]
REFERENCES: @Name is [role]. @HeroProduct is the product. @SetName is the location.
[SET ANCHOR in one or two sentences]
HOW IT OPENS: [CUT: new camera setup; current state: ... | CONTINUATION: begins from the attached @PrevFrame with no reset]
CAMERA: [shot size], [angle], [lens], [one move or "locked off"].
ACTION: @Name [starting state], then [one action with a clear end].
AUDIO:
Dialogue: @Name, [voice description], says: [line, about 2.5 words per second].
SFX: [one sound tied to a visible action].
Ambient: [one background bed].
Music: [none, or mood and tempo with no lyrics].
Not heard: no other voices, no laugh track.
ENDS ON: [exact final frame].
RULES: exactly [N] seconds, one location, no cuts. Faces, wardrobe and @HeroProduct do not change. [PRODUCT LOCK] No on-screen text.
```

**T7. Frames to Video (motion only).** Google's image-to-video rule is to describe only the motion and not re-describe the picture ([Vertex best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)); keep start and end frames close in subject, light and angle ([Nereo prompts](https://www.nereo.io/blog/google-flow-prompts)). Voice references error outside Ingredients, so keep Frames shots wordless or put the line in post.

```text
Starting exactly on the first frame and ending exactly on the last frame: [camera path], while [single subject motion]. SFX: [sound]. Ambient: [bed]. Music: none. One continuous shot, no jump cuts. Product shape, label and colors stay unchanged. No subtitles, no on-screen text.
```

**T8. Edit turn.**

```text
[One change only, e.g. "Change the mug from white to matte black."] Keep everything else the same: framing, camera, people, timing, dialogue and audio.
```

**T9. Extend.**

```text
Continue the shot without a cut: [what happens next], camera [one move]. @Name, [voice description], says: [next line]. Same lighting, wardrobe and ambience. Music: none. No on-screen text.
```

**T10. Script-to-prompts request for Gemini or the Flow Agent.** Batches of five follow Accetturo's practice ([Business Insider via AOL](https://www.aol.com/chaotic-kalshi-ad-during-nba-173937695.html)).

```text
You write Google Flow prompts for my ad. Brand bible: [paste T1]. Shot list: [paste]. Write prompts for shots [1-5] only, one per shot, using this template: [paste T6]. Rules: paste the style, product and character blocks word for word in every prompt; never refer to other shots; one action and one camera move per shot; dialogue after a colon with no quotation marks and no more than [X] words for an [N]-second shot; no hex codes, no color temperatures, no em dashes; start each prompt with the text policy.
```
