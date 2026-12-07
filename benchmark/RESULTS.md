# Measured results

971 images, 6,365 boxes, one protocol for every model: confidence 0.001, NMS IoU 0.7,
`max_det` 300, no test-time augmentation, CPU, scored on the shipped 1024 px files. Predictions
saved with `tools/predict.py`, scored with `tools/evaluate.py`.

| model | input | mAP@50 | mAP@50-95 | precision | recall |
|---|---|---|---|---|---|
| yolov8n | 640 | 0.532 | 0.387 | 0.656 | 0.491 |
| yolov8n | 416 | 0.387 | 0.261 | 0.584 | 0.377 |
| yolov8m | 640 | 0.766 | 0.648 | 0.777 | 0.698 |

## Per class, AP@50

| class | yolov8n 640 | yolov8n 416 | yolov8m 640 |
|---|---|---|---|
| car | 0.713 | 0.528 | 0.898 |
| truck | 0.467 | 0.328 | 0.698 |
| bus | 0.409 | 0.275 | 0.694 |
| motorcycle | 0.572 | 0.433 | 0.812 |
| bicycle | 0.500 | 0.369 | 0.729 |

## The caveat that matters

Labels are YOLOv8x output at `conf=0.15`, not hand annotation. These numbers measure agreement
with that label set. A model in the same family at the same preprocessing has an advantage here
that it would not have against hand-drawn boxes, and no absolute accuracy claim about Egyptian
roads follows from them. What does follow: yolov8n vs yolov8m and 416 vs 640 are valid
comparisons, because all three are scored against one fixed reference on the same images.

## Region split

439 of 971 images have a stated city. Cairo 287, Alexandria and Delta 57, Canal and Red Sea 30,
Upper Egypt 65 (held out). 532 images are excluded from the split because their city is
inferred. The zero-shot numbers above are on all 971 images, not on the split.
