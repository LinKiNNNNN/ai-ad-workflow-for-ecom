### 4.9 Documentary, mockumentary and found footage

**What and when.** Documentary framing feels like journalism, mockumentary adds deadpan comedy with a confessional glance at the lens, and found footage (doorbell cam, webcam, camcorder) is a strong scroll-stopper for "you won't believe this" demos. Name the genre and its camera grammar: handheld vox-pop with slight reframing, short lines, natural light only ([veo3ai street interview](https://www.veo3ai.io/blog/veo-3-street-interview-prompts)); Omni recognizes "webcam style", "natural smartphone zoom", "film camera", "locked off" and "punch in" ([DeepMind guide](https://deepmind.google/models/gemini-omni/prompt-guide/)), and Google's realistic examples end with "No music, just realistic real world sound" ([DeepMind](https://deepmind.google/models/gemini-omni/)).

| # | Beat | Length | Flow mode |
|---|---|---|---|
| 1 | Cold open: striking talking-head line | 8-10 s | Omni Ingredients (@Subject, @Location) |
| 2 | Handheld B-roll of the subject's world | 4-6 s x2 | Omni Text to Video or Veo Lite |
| 3 | Product in use | 6 s | Omni Ingredients or Frames |
| 4 | Second talking-head line, payoff | 8 s | Omni Ingredients |
| 5 | Mockumentary punch-in to lens | 4 s | Omni Edit ("quick zoom in to her face") |
| 6 | Lower thirds and end card | 3 s | Post |

```text
DOC STYLE: Documentary interview, locked-off tripod, medium close-up, subject framed on the left third looking just off-camera to an unseen interviewer on the right. Natural lighting only, soft window light, raw footage feel, slight sensor noise, true-to-life color. Ambient room sound. Music: none.
FOUND-FOOTAGE SWAPS: "webcam style, slightly overexposed laptop camera" / "doorbell security camera, fisheye wide angle, night infrared black-and-white, low frame rate" / "natural smartphone zoom, vertical 9:16, shaky handheld".

MOCKUMENTARY CONFESSIONAL (Omni Ingredients, 8 s, 9:16; refs @Dana, @HeroMug)
No subtitles, no captions, no on-screen text.
Mockumentary confessional in an office break room: handheld camera with a slightly clumsy quick zoom in. @Dana, 30s, office lanyard, holds @HeroMug, glances at the lens deadpan.
Dialogue: @Dana, flat and dry, says: Do I have a problem? No. Does Kevin keep stealing my coffee? Yes.
She sips without breaking eye contact. Fluorescent overhead light. Ambient: printer whirring, office murmur. Music: none.

DOCUMENTARY TALKING HEAD (only with a real review): @Subject, [voice], says: [verbatim line from a real, consented customer review].
```

**Consistency, post, pitfalls.** Keep the same subject reference and location plate for every interview shot and the same screen direction so cuts match; faceless B-roll needs no references. Add lower thirds, J-cuts and a light film grade in post. Presenting AI "interviewees" as real customers is a fake testimonial: either make the piece clearly comic and fictional, or dramatize a real customer's verbatim words with permission and label it "Dramatization. AI-generated."
