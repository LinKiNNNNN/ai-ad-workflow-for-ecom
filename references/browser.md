# Running Flow in the user's browser

Use this when the user asks Claude to generate, not only plan. Work in the browser they are signed in to. If a sign-in is needed, they do it.

## Before spending

- State the clip, length and credits, and the total for the batch. Get a yes once for that batch, then don't ask again for each clip in it. Ask again for anything outside it, including retakes.
- Never buy credits, start a plan or accept terms. Show the user what the box says and let them click.
- Approve all still pictures first. They cost 0 credits, within a daily limit.

## One paid clip

1. Set the mode, model, length, 9:16, 720p and one result.
2. Attach the picture and wait until its thumbnail shows. In Flow's picker, search the picture by name: the list re-sorts itself, and picking by position chose the wrong one.
3. Paste the prompt.
4. Read back from the page: the first and last words of the prompt, the attached picture, the length and resolution, and the credit price. If any is wrong, fix it before clicking. Skipping this wasted 21 credits (L26).
5. Generate. Confirm that one new item appeared with the right prompt before queuing the next.
6. Download with a clear name: shot number and take, such as `3A-take2.mp4`. Keep rejected takes in a `not used` folder.
7. Run `scripts/check_clip.py`, look at the frames, then log the take.

If the user wants to approve clips one at a time, stop after each. If they say to queue everything, make one review video with the shot name in the corner and a short table of problems.

## When Flow says no

| What happens | Do this |
|---|---|
| Blocked by the safety filter | Usually refunded; check the balance. Find the likely cause and change the shot honestly. Don't resend the same prompt or hunt for wording that sneaks past |
| Picture limit reached | Give the user the prompts with numbered pictures in one folder per frame, or wait. Try another free model only for simple edits |
| Wants another account | Only an account the user owns and has asked for |
| A question box, terms or payment | Stop and ask the user |

## Handing prompts to the user

Make one page with a Copy button per prompt and small previews of the pictures to attach, in order. Put the full-size pictures in a folder per frame with numbered names. Prompts call them image 1, image 2 and so on.
