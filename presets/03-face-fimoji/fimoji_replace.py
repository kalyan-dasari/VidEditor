"""Replace a speaker's face in raw video with a tracked, lip-synced cartoon Fimoji head.

Uses MediaPipe Tasks FaceLandmarker (presets/03-face-fimoji/models/face_landmarker.task)
and OpenCV to track head position, scale, tilt, eye blink, and mouth openness.
"""
import argparse
import math
import os
import cv2
import mediapipe as mp
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "face_landmarker.task")


def draw_fimoji(frame: np.ndarray, cx: int, cy: int, radius: int, angle_deg: float, jaw_open: float, blink: float) -> None:
    """Draw an expressive vector-style cartoon Fimoji head onto frame."""
    size = max(120, int(radius * 2.8))
    canvas = np.zeros((size, size, 4), dtype=np.uint8)
    hc = size // 2
    r = int(radius * 1.15)

    # Head base + outline
    cv2.circle(canvas, (hc, hc), r, (140, 224, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(canvas, (hc, hc), r, (20, 24, 32, 255), max(3, r // 18), cv2.LINE_AA)

    # Cheeks
    cheek_y = hc + int(r * 0.18)
    cv2.circle(canvas, (hc - int(r * 0.45), cheek_y), max(6, int(r * 0.15)), (150, 150, 255, 190), -1, cv2.LINE_AA)
    cv2.circle(canvas, (hc + int(r * 0.45), cheek_y), max(6, int(r * 0.15)), (150, 150, 255, 190), -1, cv2.LINE_AA)

    # Eyes (squish vertically on blink)
    eye_y = hc - int(r * 0.15)
    eye_dx = int(r * 0.34)
    eye_h = max(2, int(r * 0.16 * (1.0 - min(0.9, blink))))
    eye_w = max(5, int(r * 0.12))
    cv2.ellipse(canvas, (hc - eye_dx, eye_y), (eye_w, eye_h), 0, 0, 360, (20, 24, 32, 255), -1, cv2.LINE_AA)
    cv2.ellipse(canvas, (hc + eye_dx, eye_y), (eye_w, eye_h), 0, 0, 360, (20, 24, 32, 255), -1, cv2.LINE_AA)
    if eye_h > 4:
        cv2.circle(canvas, (hc - eye_dx - 2, eye_y - 3), max(2, eye_w // 3), (255, 255, 255, 255), -1, cv2.LINE_AA)
        cv2.circle(canvas, (hc + eye_dx - 2, eye_y - 3), max(2, eye_w // 3), (255, 255, 255, 255), -1, cv2.LINE_AA)

    # Mouth driven by jawOpen blendshape
    mouth_y = hc + int(r * 0.34)
    mouth_w = max(8, int(r * 0.28))
    mouth_h = max(3, int(r * (0.06 + 0.26 * min(1.0, jaw_open * 1.4))))
    cv2.ellipse(canvas, (hc, mouth_y), (mouth_w, mouth_h), 0, 0, 360, (30, 22, 42, 255), -1, cv2.LINE_AA)
    if mouth_h > 8:
        cv2.ellipse(canvas, (hc, mouth_y + mouth_h // 3), (mouth_w // 2, mouth_h // 3), 0, 0, 360, (120, 120, 240, 255), -1, cv2.LINE_AA)

    # Rotate canvas to match speaker head tilt
    mat = cv2.getRotationMatrix2D((hc, hc), -angle_deg, 1.0)
    rot = cv2.warpAffine(canvas, mat, (size, size), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

    # Alpha composite onto frame
    x0, y0 = cx - hc, cy - hc
    fx0, fy0 = max(0, x0), max(0, y0)
    fx1, fy1 = min(frame.shape[1], x0 + size), min(frame.shape[0], y0 + size)
    if fx1 <= fx0 or fy1 <= fy0:
        return
    sx0, sy0 = fx0 - x0, fy0 - y0
    patch = rot[sy0 : sy0 + (fy1 - fy0), sx0 : sx0 + (fx1 - fx0)]
    alpha = patch[:, :, 3:4].astype(np.float32) / 255.0
    bg = frame[fy0:fy1, fx0:fx1].astype(np.float32)
    fg = patch[:, :, :3].astype(np.float32)
    frame[fy0:fy1, fx0:fx1] = (fg * alpha + bg * (1.0 - alpha)).astype(np.uint8)


def process_video(inp: str, out: str) -> None:
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Missing face landmarker model: {MODEL_PATH}")

    BaseOptions = mp.tasks.BaseOptions
    FaceLandmarker = mp.tasks.vision.FaceLandmarker
    FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
    RunningMode = mp.tasks.vision.RunningMode

    options = FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=MODEL_PATH),
        running_mode=RunningMode.VIDEO,
        output_face_blendshapes=True,
        num_faces=1,
    )

    cap = cv2.VideoCapture(inp)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    writer = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))

    last_state = None
    idx = 0
    with FaceLandmarker.create_from_options(options) as landmarker:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            res = landmarker.detect_for_video(mp_img, int(idx * 1000.0 / fps))
            if res.face_landmarks:
                lms = res.face_landmarks[0]
                xs = [p.x * w for p in lms]
                ys = [p.y * h for p in lms]
                cx = int((min(xs) + max(xs)) * 0.5)
                cy = int((min(ys) + max(ys)) * 0.5)
                rad = int(max(max(xs) - min(xs), max(ys) - min(ys)) * 0.54)
                # Eye outer corners (33 and 263) for head roll
                dx = (lms[263].x - lms[33].x) * w
                dy = (lms[263].y - lms[33].y) * h
                angle = math.degrees(math.atan2(dy, dx))
                bs = {b.category_name: b.score for b in (res.face_blendshapes[0] if res.face_blendshapes else [])}
                jaw = float(bs.get("jawOpen", 0.0))
                blink = 0.5 * (float(bs.get("eyeBlinkLeft", 0.0)) + float(bs.get("eyeBlinkRight", 0.0)))
                last_state = (cx, cy, rad, angle, jaw, blink)
            if last_state:
                draw_fimoji(frame, *last_state)
            writer.write(frame)
            idx += 1

    cap.release()
    writer.release()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    args = ap.parse_args()
    process_video(args.input, args.output)
