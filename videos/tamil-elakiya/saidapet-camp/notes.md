# Tamil Elakiya, New Life Nutritions: Saidapet camp post

- **Client:** Coach Tamil Elakiya (spelled "Tamil Ilakkiya" in the source captions), New Life Nutritions, Saidapet.
- **Ask:** make the video faster, convert it to Instagram post size, create our own B-rolls from what is said.
- **Source:** "tamil ellakiya.mp4", 1920x1080, 62.0 s, one speaker, captions burned in, no music. Not in git.
- **Output:** 1080x1350 (4:5), 30 fps, 44.3 s. 1.25x speed plus pauses cut. A 720-wide copy under 16 MB for WhatsApp.
- **Offer lines (kept as spoken, face on screen):** special anniversary offer, 3 days only, free trial, first 10 members only.
- **CTA:** click the link below.
- **B-roll:** six 3D clips from `engine/v9-insta-post/broll3d.py`, each used once. Log in `broll_plan.csv`. No people, results or numbers of the client are shown in them.
- **Burned-in captions and the corner mark** of the source fall under the caption panel or outside the crop.

## Build

```
python3 plan.py tl.json
FONT=Poppins-Bold.ttf python3 engine/v9-insta-post/broll3d.py SCENE b3d/SCENE FRAMES WORKER WORKERS     # pip install bpy; about 35 min for all six on 4 cores
node engine/v9-insta-post/render.js tl.json ov WORKER WORKERS
python3 engine/v9-insta-post/audio.py tl.json SOURCE.mp4 au
python3 engine/v9-insta-post/comp.py tl.json SOURCE.mp4 b3d ov parts WORKER WORKERS
```
