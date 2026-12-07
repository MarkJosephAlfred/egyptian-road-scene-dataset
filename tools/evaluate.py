"""COCO-style AP from saved detections and YOLO labels.

    python evaluate.py dets.jsonl labels_dir [--classes 1,2,3,5,7]

AP per class, IoU 0.5 and 0.5:0.95, 101-point interpolation, greedy matching by
confidence. Also reports precision and recall at the confidence that maximises F1.
"""
import glob, json, os, sys
import numpy as np

IOU_THRS = np.arange(0.5, 1.0, 0.05)


def load_gt(labels_dir):
    gt = {}
    for p in glob.glob(os.path.join(labels_dir, "*.txt")):
        stem = os.path.splitext(os.path.basename(p))[0]
        boxes = []
        for line in open(p):
            parts = line.split()
            if len(parts) != 5:
                continue
            c = int(parts[0]); cx, cy, w, h = map(float, parts[1:])
            boxes.append([c, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2])
        gt[stem] = boxes
    return gt


def iou_matrix(a, b):
    if not a or not b:
        return np.zeros((len(a), len(b)))
    a = np.array(a, dtype=float); b = np.array(b, dtype=float)
    x1 = np.maximum(a[:, None, 0], b[None, :, 0]); y1 = np.maximum(a[:, None, 1], b[None, :, 1])
    x2 = np.minimum(a[:, None, 2], b[None, :, 2]); y2 = np.minimum(a[:, None, 3], b[None, :, 3])
    inter = np.clip(x2 - x1, 0, None) * np.clip(y2 - y1, 0, None)
    aa = (a[:, 2] - a[:, 0]) * (a[:, 3] - a[:, 1]); bb = (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1])
    return inter / np.maximum(aa[:, None] + bb[None, :] - inter, 1e-9)


def evaluate(dets_path, labels_dir, classes):
    gt = load_gt(labels_dir)
    dets = {}
    for line in open(dets_path):
        r = json.loads(line)
        stem = os.path.splitext(r["image"])[0]
        dets[stem] = r["dets"]
    stems = sorted(gt)
    npos = {c: sum(1 for s in stems for b in gt[s] if b[0] == c) for c in classes}
    per_class = {}
    for c in classes:
        if npos[c] == 0:
            continue
        # collect detections
        rows = []
        for s in stems:
            for d in dets.get(s, []):
                if d[0] != c:
                    continue
                rows.append((d[1], s, d[2:6]))
        rows.sort(key=lambda x: -x[0])
        aps = []
        for thr in IOU_THRS:
            used = {s: np.zeros(len(gt[s]), bool) for s in stems}
            tp = np.zeros(len(rows)); fp = np.zeros(len(rows))
            for i, (conf, s, box) in enumerate(rows):
                cand = [(j, b) for j, b in enumerate(gt[s]) if b[0] == c and not used[s][j]]
                if not cand:
                    fp[i] = 1; continue
                ious = iou_matrix([box], [b[1:] for _, b in cand])[0]
                j = int(np.argmax(ious))
                if ious[j] >= thr:
                    tp[i] = 1; used[s][cand[j][0]] = True
                else:
                    fp[i] = 1
            ctp = np.cumsum(tp); cfp = np.cumsum(fp)
            rec = ctp / npos[c]; prec = ctp / np.maximum(ctp + cfp, 1e-9)
            mrec = np.concatenate(([0.0], rec, [1.0])); mpre = np.concatenate(([1.0], prec, [0.0]))
            for i in range(len(mpre) - 2, -1, -1):
                mpre[i] = max(mpre[i], mpre[i + 1])
            idx = np.linspace(0, 1, 101)
            ap = float(np.mean(np.interp(idx, mrec, mpre)))
            aps.append(ap)
            if thr == 0.5:
                f1 = 2 * prec * rec / np.maximum(prec + rec, 1e-9)
                k = int(np.argmax(f1)) if len(f1) else 0
                p50 = float(prec[k]) if len(prec) else 0.0
                r50 = float(rec[k]) if len(rec) else 0.0
        per_class[c] = {"ap50": round(aps[0], 4), "ap": round(float(np.mean(aps)), 4),
                        "precision": round(p50, 4), "recall": round(r50, 4), "instances": npos[c]}
    if not per_class:
        return {}
    return {"mAP50": round(float(np.mean([v["ap50"] for v in per_class.values()])), 4),
            "mAP50_95": round(float(np.mean([v["ap"] for v in per_class.values()])), 4),
            "precision": round(float(np.mean([v["precision"] for v in per_class.values()])), 4),
            "recall": round(float(np.mean([v["recall"] for v in per_class.values()])), 4),
            "per_class": per_class}


if __name__ == "__main__":
    dets, labels = sys.argv[1], sys.argv[2]
    cls = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "1,2,3,5,7").split(",")]
    print(json.dumps(evaluate(dets, labels, cls), indent=1))
