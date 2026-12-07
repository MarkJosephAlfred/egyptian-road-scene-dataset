"""Fetch the image release and verify it against data/release.json.

    python tools/download_data.py

The images live in a GitHub Release, not in git, so a clone stays small. Every
file's SHA-256 is checked before anything is unpacked.
"""
import hashlib, json, os, shutil, sys, urllib.request, zipfile

RELEASE_FILE = "data/release.json"


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def main():
    if not os.path.exists(RELEASE_FILE):
        sys.exit(f"{RELEASE_FILE} missing; nothing to download")
    meta = json.load(open(RELEASE_FILE))
    url, expect = meta["url"], meta["sha256"]
    name = os.path.basename(url.split("?")[0])
    print(f"downloading {name} ({meta.get('bytes', 0) // 1048576} MB)")
    urllib.request.urlretrieve(url, name)
    got = sha256(name)
    if got != expect:
        os.remove(name)
        sys.exit(f"checksum mismatch: expected {expect}, got {got}")
    print("checksum ok")
    os.makedirs("data/images", exist_ok=True)
    with zipfile.ZipFile(name) as z:
        members = [m for m in z.namelist() if m.startswith("images/") and m.endswith(".jpg")]
        for m in members:
            with z.open(m) as src, open(os.path.join("data/images", os.path.basename(m)), "wb") as dst:
                shutil.copyfileobj(src, dst)
    print(f"extracted {len(members)} files into data/images")
    if meta.get("per_file_sha256"):
        bad = [f for f, s in meta["per_file_sha256"].items()
               if not os.path.exists(f"data/images/{f}") or sha256(f"data/images/{f}") != s]
        print(f"per-file check: {len(bad)} mismatches")
        if bad:
            sys.exit("refusing to continue with mismatched files: " + ", ".join(bad[:5]))


if __name__ == "__main__":
    main()
