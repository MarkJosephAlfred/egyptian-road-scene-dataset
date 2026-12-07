# Measured results

131 images, 1,047 boxes, one protocol: `conf=0.001`, `iou=0.7`, `imgsz` as listed,
batch 8, CPU, no TTA, no augmentation.

| model | input | mAP@50 | mAP@50-95 | precision | recall |
|---|---|---|---|---|---|
| yolov8n | 640 | 0.542 | 0.395 | 0.592 | 0.494 |
| yolov8n | 416 | 0.391 | 0.257 | 0.474 | 0.377 |
| yolov8m | 640 | 0.804 | 0.645 | 0.781 | 0.682 |

## Per class, AP@50

| class | yolov8n 640 | yolov8n 416 | yolov8m 640 |
|---|---|---|---|
| car | 0.708 | 0.526 | 0.894 |
| truck | 0.597 | 0.427 | 0.833 |
| bus | 0.469 | 0.298 | 0.742 |
| motorcycle | 0.557 | 0.404 | 0.831 |
| bicycle | 0.381 | 0.302 | 0.722 |

## The caveat that matters

Labels are YOLOv8x output at `conf=0.15`, not hand annotation. These numbers measure
agreement with that label set. A model in the same family and at the same preprocessing
has an advantage here that it would not have against hand-drawn boxes.

## Machine

Single-core CPU, PyTorch 2.14.1, ultralytics 8.4.229. Wall-clock for the whole 131-image
evaluation: yolov8n@640 14.3s, yolov8n@416 6.0s,
yolov8m@640 67.9s.
