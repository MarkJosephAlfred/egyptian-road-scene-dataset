# Sources checked, and what each one allowed

The question that decided this project was not "can I find pictures of Egyptian
streets" but "can I find pictures of Egyptian streets that I am allowed to
redistribute with annotations on them". Three sources were checked.

## Wikimedia Commons: used

- Coverage is real and varied: 344 files in Streets in Cairo, 147 in Streets in
  Egypt, 83 in Roads in Egypt, plus city categories for Alexandria, Luxor, Aswan,
  Port Said and Giza.
- Licences are per file and machine readable through the API (`LicenseShortName`,
  `LicenseUrl`, `Artist`, `Credit`, `DateTimeOriginal`). 1,040 files harvested,
  830 passed a CC0 / public domain / CC BY / CC BY-SA filter with a 1000 px minimum.
- Redistribution is permitted. Share-alike applies to derived work, so the
  annotations here are CC BY-SA 4.0 and every image keeps its own licence in
  `data/manifest.csv`.
- Attribution is checkable: each row links the Commons file page, which is the
  authoritative record of what the photographer asked for.

## Mapillary: not used

- Imagery licence is fine: Mapillary states that images are shared under
  CC BY-SA (help.mapillary.com, "CC-BY-SA license for open data").
- Access is the problem. The Graph API returns `Invalid OAuth 2.0 Access Token`
  without a registered `client_id`, and there is no anonymous read path.
- Even with a client, the Developer Terms (mapillary.com/terms, section 11)
  require the application to "materially supplement" the Mapillary services and
  not "merely redistribute Content", and require the Mapillary logo on any
  served images. A packaged image dataset is exactly the case those terms point
  at, so this source was dropped rather than argued with.

## KartaView (OpenStreetCam): not used

- API is open and needs no token: `https://api.kartaview.org/2.0/photo/` with a
  `lat`, `lng` and `radius` (maximum 500 m).
- Egypt coverage is the blocker. Nine points were probed: Tahrir Square, Zamalek,
  the Ring Road, Giza, New Cairo, 6th of October, the Cairo-Alexandria desert
  road, Alexandria and a central Cairo point. Every one returned zero photos.
  A Bucharest control point with the same query returned 9, so the request was
  right and the imagery was not there.
- Licence would have been CC BY-SA, but with no Egyptian imagery it is moot.

## What this means for the dataset

Every image here is from Commons, under a licence that permits redistribution,
with the photographer and the source page recorded per image. If a future
contributor wants to add street-level imagery from Mapillary or KartaView, the
licence question needs a written answer from that provider first, not a guess.
