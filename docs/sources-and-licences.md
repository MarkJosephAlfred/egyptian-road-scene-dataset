# Sources checked, and what each one allowed

The question that decided this project was not "can I find pictures of Egyptian
streets" but "can I find pictures of Egyptian streets that I am allowed to
redistribute with annotations on them".

## Wikimedia Commons: used, 919 of 971 images

- Harvested by category crawl and by search terms in English and Arabic, then
  geosearch around ten Egyptian cities.
- Licences are per file and machine readable through the API (`LicenseShortName`,
  `LicenseUrl`, `Artist`, `Credit`, `DateTimeOriginal`).
- Redistribution is permitted. Share-alike applies to derived work, so the
  annotations here are CC BY-SA 4.0 and every image keeps its own licence in
  `data/manifest.csv`.
- Attribution is checkable: each row links the Commons file page, which is the
  authoritative record of what the photographer asked for.

## Flickr: used, 52 of 971 images

- Only photos whose own API record carries a CC licence are included, not the
  licence an uploader typed into a description.
- The manifest keeps the licence name, the licence URL, the author and the photo
  page for each one, so every row can be checked against the source.

## Mapillary: not used

- Imagery licence is fine: Mapillary states that images are shared under
  CC BY-SA.
- Access is the problem. The Graph API returns `Invalid OAuth 2.0 Access Token`
  without a registered `client_id`, and there is no anonymous read path.
- Even with a client, the Developer Terms section 11 require the application to
  "materially supplement" the Mapillary services and not "merely redistribute
  Content", and require the Mapillary logo on any served images. A packaged image
  dataset is exactly the case those terms point at, so this source was dropped
  rather than argued with.

## KartaView (OpenStreetCam): not used

- API is open and needs no token, with a 500 m radius cap.
- Egypt coverage is the blocker: nine points across Cairo, Giza, Alexandria and
  the desert road returned zero photos, while a Bucharest control point returned
  nine on the same query. The request was right and the imagery was not there.

## Panoramax, Openverse, Unsplash and the rest

Panoramax has no usable Egyptian coverage. Openverse aggregates Flickr and
others, so its Egyptian road photos are largely the same photos already reached
directly. Unsplash and Pexels licences forbid compiling a dataset for
redistribution, so they are out on licence grounds even though the photos are
free to look at.

## What this means for the dataset

Every image here is from Commons or Flickr, under a licence that permits
redistribution, with the photographer and the source page recorded per image. If
a future contributor wants to add street-level imagery from Mapillary or
KartaView, the licence question needs a written answer from that provider first,
not a guess.
