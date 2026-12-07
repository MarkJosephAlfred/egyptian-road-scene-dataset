# Annotation protocol

The labels shipped in this release are machine output. This is the protocol for
replacing them with hand-checked labels, so the benchmark measures accuracy
instead of agreement with a model.

## What to label

Five classes, COCO ids, so COCO-pretrained models evaluate without remapping:

| id | class | what counts |
|---|---|---|
| 2 | car | sedan, hatchback, SUV, pickup, taxi, police car, microbus under 9 seats |
| 7 | truck | lorry, tipper, flatbed, tanker, box truck, anything over 3.5 t |
| 5 | bus | city bus, coach, school bus, minibus from 9 seats up |
| 3 | motorcycle | motorbike, scooter, moped, anything with a rider on two wheels |
| 1 | bicycle | pedal cycle, with or without rider |

## Rules

1. Box the visible extent of the vehicle. If part of it is occluded, box the part
   you can see and stop the edge where the occluder starts.
2. Minimum 10x10 px at the stored resolution. Anything smaller is unlabelable
   and should be skipped rather than guessed.
3. Label every vehicle you can see, including parked ones, distant ones and ones
   at the frame edge. Consistency matters more than taste: if you skip parked
   cars, skip all parked cars.
4. Do not label: reflections, shadows, vehicles on billboards or posters, toy
   cars, vehicles inside shop windows.
5. Truncated at the frame edge: box the visible part. Do not extend the box past
   the image.
6. If a vehicle is genuinely ambiguous between car and truck, decide by weight
   class, and note it in the review log.

## Workflow

1. Open an image with `python tools/view_labels.py data/images/eg_007.jpg`. It
   draws the current boxes so you can see what the machine proposed.
2. Use any YOLO-format annotator (labelImg, CVAT, Label Studio). Save to
   `data/labels/<same stem>.txt` in `class cx cy w h` normalised form.
3. Second pass: a different person reviews every image against the first pass and
   records disagreements. Report the count of boxes added, removed and moved.
4. Only after both passes should `benchmark/RESULTS.md` be regenerated and the
   README caveat about machine labels be removed.

## Honest reporting

When the labels are hand-checked, record in the README: how many images, who
labelled, who reviewed, the disagreement count, and what fraction of boxes moved.
Without those four numbers a "hand-labelled" claim is not checkable.
