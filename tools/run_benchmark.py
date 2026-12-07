"""Reproduce the benchmark table.

    python tools/run_benchmark.py [--models yolov8n-640,yolov8n-416,yolov8m-640]

Runs predict.py then evaluate.py for each config, prints the table and writes
benchmark/results.json. Needs the images in data/images (tools/download_data.py).
"""
import json, os, subprocess, sys

CONFIGS = {"yolov8n-640": ("yolov8n.pt", 640), "yolov8n-416": ("yolov8n.pt", 416),
           "yolov8m-640": ("yolov8m.pt", 640)}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(cmd):
    return subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True, text=True).stdout


def main(which):
    out = {}
    for tag in which:
        model, imgsz = CONFIGS[tag]
        dets = f"/tmp/dets_{tag}.jsonl"
        print(f"{tag}: predicting")
        run([sys.executable, "tools/predict.py", model, str(imgsz), dets, "0.001", "data/images"])
        res = json.loads(run([sys.executable, "tools/evaluate.py", dets, "data/labels", "1,2,3,5,7"]))
        out[tag] = res
        print(f"{tag}: mAP50 {res['mAP50']}  mAP50-95 {res['mAP50_95']}")
    json.dump(out, open(os.path.join(ROOT, "benchmark/results.json"), "w"), indent=1)
    print("\n| model | input | mAP@50 | mAP@50-95 | precision | recall |")
    print("|---|---|---|---|---|---|")
    for tag, v in out.items():
        n, s = tag.rsplit("-", 1)
        print(f"| {n} | {s} | {v['mAP50']:.3f} | {v['mAP50_95']:.3f} | {v['precision']:.3f} | {v['recall']:.3f} |")


if __name__ == "__main__":
    args = sys.argv[1:]
    which = list(CONFIGS)
    if "--models" in args:
        which = args[args.index("--models") + 1].split(",")
    main(which)
