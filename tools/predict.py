"""Run one model config over the images and save detections to JSONL (resumable).

    python predict.py MODEL IMGSZ OUT.jsonl [CONF]
"""
import json, os, sys, time, glob
import torch
torch.set_num_threads(1)
from ultralytics import YOLO
model_path, imgsz, out_path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
conf = float(sys.argv[4]) if len(sys.argv) > 4 else 0.001
imdir = sys.argv[5] if len(sys.argv) > 5 else "ship"
imgs = sorted(glob.glob(os.path.join(imdir, "*.jpg")))
done = set()
if os.path.exists(out_path):
    for line in open(out_path):
        try: done.add(json.loads(line)["image"])
        except Exception: pass
todo = [p for p in imgs if os.path.basename(p) not in done]
m = YOLO(model_path)
t0 = time.time(); n = 0
with open(out_path, "a") as f:
    B = 4
    while todo and time.time() - t0 < 95:
        batch = todo[:B]; todo = todo[B:]
        res = m.predict(batch, imgsz=imgsz,
                        conf=conf, iou=0.7, verbose=False, device="cpu", batch=B, max_det=300)
        for p, r in zip(batch, res):
            H, W = r.orig_shape
            dets = []
            for b in r.boxes:
                x1, y1, x2, y2 = [float(v) for v in b.xyxy[0]]
                dets.append([int(b.cls[0]), round(float(b.conf[0]), 4),
                             round(x1 / W, 6), round(y1 / H, 6), round(x2 / W, 6), round(y2 / H, 6)])
            f.write(json.dumps({"image": os.path.basename(p), "w": W, "h": H, "dets": dets}) + "\n")
            n += 1
        f.flush()
print(f"wrote {n}, total {len(done)+n} of {len(imgs)}")
