"""Evaluate COCO-pretrained YOLO models on this set with one protocol.

    python tools/run_benchmark.py

Writes benchmark/results.json and prints the table used in the README.
Class ids in data/labels are COCO ids, so nothing is remapped here.
"""
import json, os, time
from ultralytics import YOLO

CONFIGS = [("yolov8n", 640), ("yolov8n", 416), ("yolov8m", 640)]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "data.yaml")
CLASSES = ["bicycle", "car", "motorcycle", "bus", "truck"]


def main():
    out = {}
    names = {}
    for model_name, imgsz in CONFIGS:
        t0 = time.time()
        m = YOLO(f"{model_name}.pt")
        names = m.names
        v = m.val(data=DATA, imgsz=imgsz, batch=8, conf=0.001, iou=0.7,
                  verbose=False, plots=False)
        idx = list(v.box.ap_class_index)
        tag = f"{model_name}-{imgsz}"
        out[tag] = {
            "mAP50": round(float(v.box.map50), 4),
            "mAP50_95": round(float(v.box.map), 4),
            "precision": round(float(v.box.mp), 4),
            "recall": round(float(v.box.mr), 4),
            "per_class_ap50": {names[i]: round(float(v.box.ap50[j]), 4)
                               for j, i in enumerate(idx)},
            "seconds": round(time.time() - t0, 1),
        }
        print(tag, out[tag])
    with open(os.path.join(ROOT, "benchmark", "results.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\n| model | input | mAP@50 | mAP@50-95 | precision | recall |")
    print("|---|---|---|---|---|---|")
    for tag, v in out.items():
        name, size = tag.rsplit("-", 1)
        print(f"| {name} | {size} | {v['mAP50']:.3f} | {v['mAP50_95']:.3f} | "
              f"{v['precision']:.3f} | {v['recall']:.3f} |")


if __name__ == "__main__":
    main()
