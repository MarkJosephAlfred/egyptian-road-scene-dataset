"""Generate the licence summary from the manifest, so it cannot go stale.

    python tools/build_manifest_notes.py > docs/licence-mix.md
"""
import collections, csv, sys

def main(path="data/manifest.csv"):
    rows = list(csv.DictReader(open(path)))
    lic = collections.Counter((r.get("license") or "UNKNOWN").strip() for r in rows)
    sa = sum(n for l, n in lic.items() if "SA" in l.upper())
    print(f"{len(rows)} images.\n")
    print("| licence | images | share-alike |")
    print("|---|---|---|")
    for l, n in sorted(lic.items(), key=lambda x: -x[1]):
        print(f"| {l} | {n} | {'yes' if 'SA' in l.upper() else 'no'} |")
    print(f"\n{sa} of {len(rows)} images are share-alike ({100*sa/len(rows):.0f}%). "
          "The annotations are CC BY-SA 4.0 either way; the share-alike count is what "
          "a user must honour when they redistribute the images themselves.")
    missing = [r for r in rows if not (r.get("author") or "").strip()
               or not (r.get("source_page") or "").startswith("http")]
    print(f"\nRows missing an author or a source page: {len(missing)}")
    if missing:
        print("ids:", ", ".join((r.get("id") or "?") for r in missing[:20]))

if __name__ == "__main__":
    main(*(sys.argv[1:2] or []))
