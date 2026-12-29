# Keeping a product real and the same in every shot

Read this whenever a product is held, used or shown. Researched 29 December 2026 from Google's pages, public GitHub skills and this skill's own takes. **Own** = seen in our takes. **Tested elsewhere** = a source reports running it. **Trial** = sensible, not yet proven here.

No source had a tested way to keep a small product the same size in close, medium and wide shots. So size is set in the still, measured, and never left to the video model.

## The method

1. **Build a product kit once** (below).
2. **Make one approved master still** of the presenter holding the product, 9:16, in Nano Banana 3.
3. **Make each shot size as its own still**, one or two edits away from the master. Never ask the video model to zoom from wide to close. (Trial)
4. **Measure the size** with `scripts/product_check.py --product`. Fix it before paying. (Own: words alone did not shrink it enough)
5. **Lay the real label on** with `scripts/fixlabel.py`. (Own)
6. **Animate from that still**, 3 to 5 s, one small action. Silent: Frames, start frame. Talking: Ingredients with only the approved still. (Own)
7. **Sweep the whole clip** with `scripts/product_check.py`, not just the first and last frame. One team's defect at 11.0 s was missed by looking at one frame per shot ([Scenario](https://github.com/scenario-labs/skills/blob/HEAD/skills/scenario-consistency/SKILL.md)). (Tested elsewhere)
8. **Lock the label** with `scripts/labellock.py` where the product is held still. (Own)
9. **Cut in real footage** for the twist, the label close-up, the balm on skin and any result.

## Product kit

One picture per state, because a model given a capped product will invent the uncapped one: capped front, uncapped front, twisted up, side, back, and the angle seen when it is tipped onto skin. Add one photo of the real product in a real hand: it carries size, shape and label together.

- Plain background, even light, no glare on the label. Google asks for "plain or segmented" backgrounds ([Flow Help](https://support.google.com/flow/answer/16353334?hl=en)).
- Attach only the state and angle the shot shows. Front-only pictures keep the camera near the front.
- Give each picture one job and say it in the prompt: front for the label, side for the shape, hand for the size only. With three slots, drop the label close-up before the side view.
- Make a new state by editing the approved picture: "Keep the same hand, camera, product size and proportions. Change only this: the cap is off."
- Separate pictures, never a grid or turnaround sheet in a video slot: the model may animate the grid.
- Measure the real product with a ruler. Write down height, width, and how it compares with the hand in the photo.
- A size guide must match the style of the ad. A cartoon hand is no guide for a human one.

**Product lock.** Write these four lines once and keep them in the brand file. vargHQ's version fixed a drifting product in the one test they show, on another video model ([product lock](https://github.com/vargHQ/skills/blob/HEAD/varg-product-lock/SKILL.md)). (Trial here)

1. Fixed shape: height, width, number of parts, cap shape
2. Fixed surface: colors, clear or solid, label layout
3. Allowed movement: held still, small tilt, slow raise
4. Never: taller, wider, glossier, second cap, new text, mirrored label

Paste line 3, plus "same shape, size and label from first frame to last", into the clip prompt. Use the full four lines for making and checking stills.

**Attach the product picture to every shot that shows it**, even in the background. In one reported test a prop detail came out right 0 times in 22 when only the person's sheet was attached ([props](https://github.com/vargHQ/skills/blob/HEAD/character-passport/references/props.md)).

## True size in every framing

Share of the frame = product height divided by the real height the frame shows, when the product is as far from the lens as the scene. These are sums, not test results. Example for a product 8 cm tall:

| Framing, 9:16 | Real height shown | Product height in frame | Label |
|---|---|---|---|
| Macro, product and fingers | about 16 cm | 50% | Readable: use real footage or a locked label |
| Hand close-up | about 25 cm | 32% | Brand name readable |
| Heel or skin application | about 40 cm | 20% | Large words only |
| Selfie, chest up | about 60 cm | 13%, up to about 20% if held toward the lens | Large words at best |
| Waist up | about 90 cm | 9% | Colors and shape only |
| Full body | about 190 cm | 4% | Don't rely on it being recognised |

- Describe size against the hand that holds it, not in centimetres alone: how many fingers it covers, and what shows above and below the hand.
- Hold it beside the face or chest, not pushed at the lens. A push toward the lens really does make it bigger, so it looks like a size error in the next cut.
- To check a still, draw one line along the product and one along the holding hand:
  `python scripts/product_check.py still.jpg --product x1,y1,x2,y2 --cm 8 --guide x1,y1,x2,y2=8.5`
  Use a length on the same hand that you know, such as the width across four fingers. Over 10% off: scale it before animating.

## Prompt wording

With the product attached, call it "the product" and spend the words on the hand, the action and the camera. Describing the look again can fight the picture ([Scenario](https://github.com/scenario-labs/skills/blob/HEAD/skills/scenario-gemini-omni/SKILL.md)). This is the exception to "describe everything in full": people, clothes and rooms still get their full block. (Trial)

**Master still (Nano Banana 3).** Picture 1 is the presenter, 2 the room, 3 the real product in a real hand. (Trial)

```text
Use my 3 pictures to make one vertical 9:16 phone photo. Picture 1 is the woman, picture 2 is the room, picture 3 is the real product in a real hand and is the guide for its true size. She is [AGE], framed from the chest up, holding the product beside her chin with her thumb in front and four fingers behind, label facing the lens and not covered. The product keeps the same size against her fingers as in picture 3. Ordinary phone photo by a window: pores on her nose and cheeks, fine lines at her eyes, slightly uneven skin tone, a few loose hairs, uneven daylight. Copy the label exactly. No other text.
```

**Next framing, from the master, same chat.** Always go back to the master, not to the last edit: long chains soften detail. (Trial)

```text
Make a new picture from the first approved picture. Keep the same woman, clothes, room, light and product, and keep the product the same size against her fingers. Change only the framing: [HAND CLOSE-UP / WAIST UP / SEATED, APPLYING IT TO HER HEEL]. Vertical 9:16, no other text.
```

**Clip, product held (Omni).** (Trial for realistic people; the same approach, not these exact words, held in five 3D clips)

```text
No subtitles, no captions, no on-screen text.
One continuous 4-second vertical 9:16 shot, real phone video, daylight from a window.
Begin exactly on the attached picture and keep its framing, light, woman and product.
She holds the product still beside her chin, label facing the lens, and tilts her head slightly. Her hand stays the same distance from the lens and her fingers do not move on the product.
Camera locked off. Nobody speaks, mouth stays closed.
SFX: none. Ambient: quiet room. Music: none.
No cuts. The product keeps the same shape, size and label from the first frame to the last. Nothing new appears.
```

## Hands and camera

- Fingers hold the plain base or the back, never across the label. Once something covers the label, the model redraws it afterwards, so cut before that.
- Give it weight: the hand settles, then stops. A product that starts and stops without effort looks like it floats.
- Camera, safest first: locked, slow push-in, small slide, 15 degree arc. Move up one step only when the step below held. No spins, whips or fast zooms with a labelled product.
- Never ask for a readable label, two hands working and a talking face in one shot. Split it.

## Test the kit before a full ad

Make the product still at each size the ad needs: hand close-up, chest up, applying. Record pass or miss for shape, size, label, color and number of parts. Don't average a miss away: fix that picture first. Stills are free, clips are not.

## Actions: safest first

| Action | How |
|---|---|
| Held still, small head movement | Generate |
| Raised slowly into frame | Generate, at most a 10 to 25 degree turn |
| Balm already touching skin, one short slow stroke | Generate the picture with contact already made, then one stroke. Real footage is better |
| Cap coming off, balm twisting up | No source shows this working. Cut from capped to uncapped, or film it |
| Fingers crossing the label, fast turns, walking while handling it | Avoid. Do one or the other |

A generated clip may show how to hold or place the product. It may not show a result.

## When a clip comes back wrong

1. Size, shape or label wrong in the still: fix the still, free. Never hope the clip corrects it.
2. Good clip, wrong product: one edit turn, naming what stays, then "Replace the product with the one in the attached picture, present from the very first frame. Keep everything else the same." Costs normal credits. (Trial)
3. Label only: `scripts/labellock.py`, free.
4. Two failed takes: use the still with a slow zoom, or real footage.

**Draft and keeper.** A new run at a higher resolution is a new take, not the same clip sharper. If a 360p draft is good, upscale that draft. Check first that the label survived; where it is large in frame, start at 720p. 360p drafts elsewhere had thin black bars, so look at the top and bottom edges.

## Reading the checker

`python scripts/product_check.py clip.mp4 --label approved-still.jpg --box x0 y0 x1 y1 --sheet sheet.jpg`

Use the clip's own approved still as the label picture. A different photo of the same product gives low scores and misses small labels. (Own) "Not found" means blur, a covered or a changed label: look at that frame. A size change can be a real move toward the lens: compare it with the hand.

`python scripts/color_check.py host.mp4 product.mp4` compares a cutaway's color with the presenter's.
