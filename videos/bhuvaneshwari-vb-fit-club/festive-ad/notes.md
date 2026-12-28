# Bhuvaneshwari Vinodh, VB FIT CLUB: festive season Meta ad

- **Client:** Bhuvaneshwari Vinodh, VB FIT CLUB. 14 years of experience (spoken and in the script).
- **Ask:** Meta ad from her talking video, with before/after images, two created B-rolls, strong music and effects, Tanglish subtitles from the supplied script.
- **Source:** Drive folder `1uZC7M5XAur_L30PhGkGlu6OVv8k7j4ui`: talking video (478x850, about 20 fps, 49.6 s), consultation video, seven before/after images. Not in git.
- **Output:** 1080x1920, 30 fps, 36.2 s (1.2x, pauses cut, 2.4 s end card) and a 720-wide copy under 16 MB.
- **Subtitles:** she rewords the script on camera, so captions follow her voice in the script's Tanglish spelling. Script lines she does not say are on-screen text: "Oru pudhu beginning", "Festive season special offer" and the end card line.
- **CTA:** she says "keezha irukkura link-la register pannikkonga" (script: click the button). The button on screen reads REGISTER NOW.
- **Photos used:** six pairs. Baked-in kg numbers and a child in one picture are cropped out. The 40 kg to 45 kg pair is left out: it is a weight gain, and unclear without the numbers.
- **Before going live:** Meta often rejects before/after pictures in weight ads. No offer details were supplied, so none are shown.

## Build

```
python3 plan.py tl.json                                            # photos.json sits next to the client photos
ffmpeg -i SOURCE.mp4 -an -r 60 -crf 8 s60.mp4                      # the same for the consultation video: c60.mp4
FONT=Poppins-ExtraBold.ttf python3 engine/v10-festive-reel/broll3d.py later b3d/later 112 WORKER WORKERS    # then: steps b3d/steps 96
node engine/v10-festive-reel/render.js tl.json photos.json ov WORKER WORKERS
python3 engine/v10-festive-reel/audio.py tl.json SOURCE.mp4 au
python3 engine/v10-festive-reel/comp.py tl.json s60.mp4 c60.mp4 b3d ov parts WORKER WORKERS                 # then concat the parts and add au/mix.wav
```
