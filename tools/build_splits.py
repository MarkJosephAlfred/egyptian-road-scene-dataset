"""Bucket the dataset into regions and write a region-held-out split.

    python tools/build_splits.py

Writes data/splits.json and data/data_regions.yaml.

Rows whose city is missing, or whose city was inferred rather than stated in the
source record, are left out of the split. A guessed location cannot define a
held-out region.
"""
import csv, json, os, sys

# city -> region. Anything not listed is left out of the split on purpose.
REGION_OF = {
    "cairo": "cairo", "giza": "cairo", "new cairo": "cairo", "6th of october": "cairo",
    "alexandria": "alexandria_delta", "mansoura": "alexandria_delta", "tanta": "alexandria_delta",
    "benha": "alexandria_delta", "zagazig": "alexandria_delta", "damanhur": "alexandria_delta",
    "kafr el sheikh": "alexandria_delta", "damietta": "alexandria_delta",
    "luxor": "upper_egypt", "aswan": "upper_egypt", "minya": "upper_egypt",
    "sohag": "upper_egypt", "qena": "upper_egypt", "assuit": "upper_egypt", "assiut": "upper_egypt",
    "beni suef": "upper_egypt",
    "port said": "canal_sinai", "ismailia": "canal_sinai", "suez": "canal_sinai",
    "sharm el-sheikh": "canal_sinai", "sharm el sheikh": "canal_sinai", "arish": "canal_sinai",
    "hurghada": "canal_sinai",
    "roads elsewhere": "intercity_roads", "egypt unspecified": "intercity_roads",
}
HELD_OUT = "upper_egypt"
COL_ALIASES = {"city": ["city", "city_or_place", "place"], "id": ["id", "image_id", "stem"],
               "city_source": ["city_source", "location_source", "geo_source"]}


def pick(row, key):
    for name in COL_ALIASES[key]:
        if name in row:
            return (row.get(name) or "").strip()
    return ""


def main(manifest="data/manifest.csv"):
    rows = list(csv.DictReader(open(manifest)))
    if not rows:
        sys.exit("empty manifest")
    buckets, skipped = {}, {"no_city": 0, "inferred_city": 0, "unknown_city": 0}
    for r in rows:
        city = pick(r, "city").lower()
        source = pick(r, "city_source").lower()
        if not city:
            skipped["no_city"] += 1
            continue
        if source in ("inferred", "guessed", "inferred_from_title"):
            skipped["inferred_city"] += 1
            continue
        region = REGION_OF.get(city)
        if not region:
            skipped["unknown_city"] += 1
            continue
        buckets.setdefault(region, []).append(pick(r, "id"))

    regions = sorted(buckets)
    if HELD_OUT not in buckets:
        sys.exit(f"held-out region {HELD_OUT} has no images; regions present: {regions}")
    train = [i for reg in regions if reg != HELD_OUT for i in buckets[reg]]
    splits = {"held_out": HELD_OUT, "regions": {k: len(v) for k, v in buckets.items()},
              "train": sorted(train), "test": sorted(buckets[HELD_OUT]),
              "skipped": skipped, "n_images": len(rows)}
    json.dump(splits, open("data/splits.json", "w"), indent=1)

    with open("data/train.txt", "w") as f:
        for i in splits["train"]:
            f.write(f"data/images/{i}.jpg\n")
    with open("data/test.txt", "w") as f:
        for i in splits["test"]:
            f.write(f"data/images/{i}.jpg\n")

    names = {}
    yaml_path = "data/data.yaml"
    if os.path.exists(yaml_path):
        for line in open(yaml_path):
            if line.strip().startswith(tuple(f"{i}:" for i in range(80))):
                k, v = line.split(":", 1)
                names[int(k)] = v.strip()
    with open("data/data_regions.yaml", "w") as f:
        f.write("# Region-held-out split written by tools/build_splits.py\n")
        f.write("path: .\ntrain: data/train.txt\nval: data/test.txt\ntest: data/test.txt\nnames:\n")
        for k in sorted(names):
            f.write(f"  {k}: {names[k]}\n")
    print(json.dumps({k: v for k, v in splits.items() if k not in ("train", "test")}, indent=1))
    print(f"train {len(splits['train'])}  test {len(splits['test'])}")


if __name__ == "__main__":
    main()
