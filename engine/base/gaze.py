"""Per-frame head pose + eye direction, to find takes where the speaker looks into the camera.
python3 gaze.py <video> <out.json> [fps]  (needs face_landmarker.task next to this script or in $FACE_MODEL)"""
import sys, json, subprocess, os, math
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
src, out = sys.argv[1], sys.argv[2]; FPS = float(sys.argv[3]) if len(sys.argv) > 3 else 10
W, H = 540, 960
model = os.environ.get('FACE_MODEL', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'face_landmarker.task'))
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=mpt.BaseOptions(model_asset_path=model), running_mode=vision.RunningMode.VIDEO,
    output_face_blendshapes=True, output_facial_transformation_matrixes=True, num_faces=1))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
res = []; i = 0
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    r = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=fr), int(i * 1000 / FPS))
    t = round(i / FPS, 2); i += 1
    if not r.face_landmarks: res.append(dict(t=t, face=0)); continue
    M = np.array(r.facial_transformation_matrixes[0])[:3, :3]
    yaw = math.degrees(math.atan2(-M[2, 0], math.hypot(M[2, 1], M[2, 2])))
    pitch = math.degrees(math.atan2(M[2, 1], M[2, 2]))
    b = {c.category_name: c.score for c in r.face_blendshapes[0]}
    # horizontal eye direction: + = looking toward image right (speaker's left), - = toward image left
    eh = (b['eyeLookOutLeft'] + b['eyeLookInRight'] - b['eyeLookInLeft'] - b['eyeLookOutRight']) / 2
    ev = (b['eyeLookUpLeft'] + b['eyeLookUpRight'] - b['eyeLookDownLeft'] - b['eyeLookDownRight']) / 2
    res.append(dict(t=t, face=1, yaw=round(yaw, 1), pitch=round(pitch, 1), eh=round(eh, 3), ev=round(ev, 3),
                    blink=round((b['eyeBlinkLeft'] + b['eyeBlinkRight']) / 2, 2)))
json.dump(res, open(out, 'w'))
print(src, len(res), "frames", flush=True); os._exit(0)
