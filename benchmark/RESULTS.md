# Measured results

131 images, 1,047 boxes, one protocol for every model: `conf=0.001`, `iou=0.7`, `imgsz` as
listed, batch 8, CPU, no test-time augmentation, no augmentation, scored on the 1024 px
images as shipped.

| model | input | mAP@50 | mAP@50-95 | precision | recall |
|---|---|---|---|---|---|
| yolov8n | 640 | 0.537 | 0.393 | 0.568 | 0.507 |
| yolov8n | 416 | 0.403 | 0.264 | 0.505 | 0.376 |
| yolov8m | 640 | 0.793 | 0.636 | 0.763 | 0.684 |

## Per class, AP@50

| class | yolov8n 640 | yolov8n 416 | yolov8m 640 |
|---|---|---|---|
| car | 0.709 | 0.528 | 0.891 |
| truck | 0.587 | 0.432 | 0.818 |
| bus | 0.459 | 0.332 | 0.720 |
| motorcycle | 0.550 | 0.425 | 0.812 |
| bicycle | 0.383 | 0.300 | 0.724 |

## The caveat that matters

Labels are YOLOv8x output at `conf=0.15`, not hand annotation. These numbers measure
agreement with that label set. A model in the same family at the same preprocessing has an
advantage here that it would not have against hand-drawn boxes, and no absolute accuracy
claim about Egyptian roads follows from them. What does follow: yolov8n vs yolov8m and 416
vs 640 are valid comparisons, because all three are scored against one fixed reference.

## Machine

Single-core CPU, PyTorch 2.14.1, ultralytics 8.4.229. Wall-clock for the whole 131-image
evaluation: yolov8n@640 13.4s, yolov8n@416 5.5s,
yolov8m@640 67.8s.
