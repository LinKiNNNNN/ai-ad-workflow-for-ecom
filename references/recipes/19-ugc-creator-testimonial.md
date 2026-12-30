### 4.19 UGC creator video (made for real)

**What and when.** One person talks to their phone at home, shows the product, uses it, and keeps talking. No cutaways, captions, music or effects unless asked. Five videos of 24 to 32 s were made this way in December 2026 as portfolio samples; how well the format sells is not known.

**The legal line, first.** An AI person may not say they used or liked the product in anything that is published to sell. Give them facts, or a real customer's review with permission (`references/compliance.md`). Private samples can show the style, but say plainly that such a script can't run as an ad.

**Order**

1. **Script** word for word, split at line ends into clips of 4 to 8 s. About 24 to 32 s needs five to seven clips.
2. **Cast.** Agree age, background and look with the client, then make the faces with P16. Put them side by side (L45).
3. **Picture set per person,** free: A talking with empty hands, B holding the product (P15), C using it or the skin close up. Get all of them approved before paying.
4. **Moves.** Study real footage of the product, write the motion card, then P18 or one move per clip (L41).
5. **Price it** from the clip list at 3 credits a second and get a yes. Test the hardest product clip first.
6. **Clips** with P17, each started from the picture its line needs.
7. **Check words and lips** of every take before editing (L28).
8. **Cut** with `scripts/clean_cut.py` (`references/edit-capcut.md`, Simple UGC video).
9. **Voice.** The client picks from previews; Voice Changer over the cut's own speech, then a light room echo (`references/voice.md`).
10. **Final check** with `clean_cut.py check`, then look at every cut and pause. Ask the client to listen once.

| Beat | Picture | Notes |
|---|---|---|
| Hook, a small confession or complaint | A | Mid-thought, no product yet |
| The problem in one detail | A | |
| "So I bought this" | B | Product appears on the line that names it |
| Use or twist | C or P18 | The voice can run over it |
| What changed | A or C | Real proof only, if it will be published |
| Dry last line | A | No sales voice |

**Costs, measured.** Five videos, 137 s finished: 543 Flow credits for 31 clips and one retake, about 4 credits per finished second. Voices are separate.

**Watch out**

- Too much editing was the biggest waste of time: three rejected versions before the plain one (L50).
- One voice, one room and one mood per person. Accents and pace go in the prompt in plain words.
- Several videos can share the work, but give each person their own Flow project so pictures don't get mixed up.
