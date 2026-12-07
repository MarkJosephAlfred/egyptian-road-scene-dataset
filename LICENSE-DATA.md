# Data licence

Two different things are licensed here.

## 1. The annotations (data/labels)

Released under Creative Commons Attribution-ShareAlike 4.0 International
(CC BY-SA 4.0). https://creativecommons.org/licenses/by-sa/4.0/

The annotations are derived from the photographs, and most of the photographs
are themselves CC BY-SA, so the annotations carry the same licence. If you
publish a model, a paper, a derived dataset or anything else built on these
labels, you must credit the photographers and keep the same licence on what you
publish from them.

## 2. The photographs (data/images)

Each photograph keeps the licence its photographer gave it. Nothing here
relicenses an image. data/manifest.csv has one row per image with:

- `license` and `license_url`: the exact licence
- `author`: the photographer as credited on Wikimedia Commons
- `credit`: the credit line where one is recorded
- `source_page`: the Commons file page, which is the authoritative record

Licences in this set: CC BY-SA 4.0, CC BY-SA 3.0, CC BY-SA 2.0, CC BY-SA 2.5,
CC BY 3.0, CC BY 3.0 pl, CC BY 2.0, CC BY 4.0, CC0 and public domain.

## What you must do if you use this

1. Keep `data/manifest.csv` with the data. It is the attribution record.
2. Credit each photographer whose image you use, name the licence, and link the
   source page. The Commons file page shows the exact wording that photographer
   asked for.
3. If you redistribute the images or a derivative of them, keep the same
   licence on that redistribution (share-alike).
4. Do not strip the manifest and pass the images on as your own.

Images were downloaded at 1280 px wide and stored here at 1024 px wide. They
are resized copies, not originals; the `original_url` column links the source
file if you need full resolution.
