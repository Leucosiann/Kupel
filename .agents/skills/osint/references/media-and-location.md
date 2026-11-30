# Media, Documents, and Location Module (Archetype: Visual / Contextual)

Load this module when the seed or pivot involves photographs, screenshots,
videos, audio, documents (PDF, Office files), reverse visual search, media
provenance/verification, geolocation, or chronolocation.

> **Core Discipline:** Visual and geospatial OSINT is **iterative and
> hypothesis-driven**, not a single lookup. Always **decompose the artifact
> first**, form testable geographic/temporal hypotheses, and **triangulate
> independent landmarks** before claiming an exact location or date.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Local or linked image, video clip or keyframe, screenshot of
a post/map/app, PDF or Office document, satellite/street imagery, or a claim
tied to a visual artifact ("Where/when was this taken? Is this footage genuine?").

**Core questions answered:**
- What is the artifact's provenance (earliest observable appearance, original publisher, edits/re-uploads)?
- What verifiable metadata exists (EXIF, XMP, container streams, PDF/Office properties)?
- **Where** was it captured (Geolocation — from macro region down to triangulated coordinates)?
- **When** was it captured (Chronolocation — lower/upper date bounds, season, sun/weather time window)?
- Are there signs of manipulation, repurposing (old media used for a new event), mirroring, or synthetic/AI generation?

---

## 2. Analysis Workflow

### Phase A — File & Metadata Inspection (When Local File Is Available)
1. **Record file identity:** Filename, size, SHA-256 hash, format/container.
2. **Extract metadata passively** (e.g., EXIF/XMP/IPTC for images, stream/atom
   tags for video, PDF `/Info` & XMP or Office `docProps/core.xml` for
   documents):
   - Camera make/model, lens, focal length, software/editor tags, timestamps
     (`DateTimeOriginal`, `ModifyDate`, timezone offsets), GPS tags, PDF
     author/creator/producer/embedded font or file paths.
3. **Evaluate metadata skepticism:**
   - Most social platforms (X, Instagram, WhatsApp, Facebook, Telegram compressed)
     **strip EXIF automatically**. Missing EXIF is normal, not proof of tampering.
   - EXIF and document properties are **easily edited or inherited from templates**;
     treat metadata as a **lead (`Derived`)** that still needs visual/contextual
     corroboration (`A2`/`A1`) before concluding location or authorship.

### Phase B — Systematic Visual Decomposition (BEFORE Searching)
Scan the image or video keyframes systematically and list **literal observed
features** without jumping to conclusions:

| Dimension | Concrete Visual Clues to Extract |
| :--- | :--- |
| **Text & Script** | Language, alphabet/diacritics, shop signs, street names, slogans, phone number formats, domain URLs, watermark/logo text |
| **Transport & Roads** | Driving side (left vs. right), license plate shape/color/bands, road markings/colors, crosswalk style, traffic lights, transit/bus/taxi livery |
| **Infrastructure** | Utility pole material/crossarms, street lamps, bollards, fire hydrants, mailbox/trash bin design, pedestrian signs |
| **Architecture** | Roof styles/tiles, window shutters/frames, balcony railings, masonry/concrete patterns, religious structures, distinctive skyline towers |
| **Environment & Terrain** | Coastline/river/mountain profile, soil color, vegetation species (palm, pine, birch, olive), elevation/horizon shape |
| **Lighting & Weather** | Shadow direction & length, sun altitude, cloud cover, wet/snowy surfaces, clothing weight, foliage season |
| **People, Uniforms & Brands** | Local chain stores, bank/telecom logos, emergency/municipal uniforms, flags, electrical outlet types (indoors) |

*Video tip:* Extract multiple distinct keyframes (establishing wide shot, panning
turns, background signs, reflections, audio cues like sirens/accents/announcements).

### Phase C — Provenance & Reverse Visual Search
1. **Check mirroring/cropping first:** Look at text, steering-wheel side, watch
   or button placement, and famous asymmetric landmarks; flip mentally or locally
   if mirrored.
2. **Run targeted reverse searches:**
   - **Full-frame search:** Find exact reposts, news articles, stock photos, or
     earlier uploads to establish **earliest observable publication date**
     (this sets a hard *upper bound* on capture date!).
   - **Cropped landmark/object search:** Crop tightly around a distinctive
     building, statue, mountain skyline, storefront sign, or unusual logo —
     excluding foreground people, watermarks, and generic sky/road.
3. **Trace upstream to origin:** Compare resolution, aspect ratio, watermarks,
   and timestamps across hits. Higher resolution and wider framing typically
   indicate closer proximity to the original source (`A2`). Flag recycled old
   media presented with a misleading new caption immediately.

### Phase D — Geolocation Funnel (Macro → Meso → Micro → Triangulation)
Narrow systematically from broad region to exact viewpoint:

1. **Macro (Hemisphere / Country):** Combine script/language, driving side,
   license plate style, road signage standards, electrical/utility style, and
   climate/vegetation.
2. **Meso (Region / City / Zone):** Pivot on observed text (business names,
   phone area codes, transit branding, street signs), skyline/topography, or
   spatial feature combinations (e.g., querying OpenStreetMap / Overpass for
   *"curved bridge + mosque/church spire + rail line within 500m"*).
3. **Micro (Exact Street & Camera Viewpoint):** Align the image against
   satellite imagery and street-level views (Google Street View, Mapillary,
   KartaView, Yandex/Bing/Apple/local street imagery). Check camera azimuth
   (direction the photographer is facing), elevation (ground vs. balcony/drone),
   and foreground-to-background parallax.
4. **Triangulation Gate (Mandatory for Exact Coordinates):**
   - To mark exact coordinates **Confirmed**, verify **≥3 independent matching
     visual/geometric features** (e.g., building facade/window count + road
     intersection angle + distant tower/ridge alignment + street furniture) in
     consistent relative position from the estimated camera point.
   - If only 1–2 features match or only the city/neighborhood is established,
     **cap precision honestly** (e.g., *"Neighborhood-level Confirmed; exact
     camera point Inferred/Unknown"*).

### Phase E — Chronolocation (When Was It Captured?)
Bound the capture window using independent lower and upper bounds:
- **Upper bound (no later than):** Earliest verified online upload (`A2`/`A3`),
  or buildings/signs visible in the frame that were later demolished/changed.
- **Lower bound (no earlier than):** Newly constructed buildings, reopened
  storefronts, dated posters/ads, car model release years, or software UI
  versions visible in the frame (verify via historical Street View and
  historical satellite imagery).
- **Occlusion / parallax false-negative guard:** Never use the *non-visibility*
  of a dated landmark (sculpture, sign, building) as an upper date bound unless
  you verify the exact sightline from the camera position is unobstructed (not
  occluded by columns, foreground objects, trees, or small lateral offset).
- **Time-of-day window:** If exact location and approximate date are known,
  use shadow direction (compass bearing relative to geographic North) and
  shadow-to-object height ratio (sun azimuth/elevation geometry) to estimate
  solar time, then cross-check historical local weather archives (cloud cover,
  rain, snow, temperature) to confirm or rule out candidate dates.

### Phase F — Manipulation and Synthetic Media Checks
Check for common distortion/fabrication signals before endorsing authenticity:
- **Context repurposing** (most common!): Real photo/video from another year or
  country attached to a new caption.
- **Visual inconsistencies:** Impossible shadow directions (two light sources
  contradicting sunlight), cloned textures, warped repeating geometry, gibberish
  micro-text on background signs, unnatural hands/reflections/wires.
- **Important Epistemic Rule:** Visual "AI detectors" and single artifacts are
  **unreliable (`Inferred` at best)**. Never declare authentic media "AI-generated"
  or vice versa based solely on a detector score; corroborate with provenance
  and concrete physical contradictions.

---

## 3. High-Value Pivot Outputs

| Observed Fact in `media-and-location` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Domain/URL on a sign, screenshot address bar, watermark, or PDF link | Domain ownership, hosting, archives | [infrastructure.md](infrastructure.md) |
| Social handle watermark, PDF author name, photographer credit, email on sign | Persona, cross-platform accounts | [selectors-and-people.md](selectors-and-people.md) |
| Business/shop name + city identified on storefront | Local registry, official website, Google/OSM listing | [organizations.md](organizations.md) / [infrastructure.md](infrastructure.md) |
| Confirmed coordinates + date window | Satellite/Street View historical timeline, local news/weather records | [pivot-and-workflows.md](pivot-and-workflows.md) |
| Aircraft tail/livery, ship hull/IMO/name, airport or port berth in media | Airframe/hull registry, live ADS-B/AIS & flag-state history | [transport-telemetry.md](transport-telemetry.md) |

---

## 4. Common Traps and False Positives

- **Franchise / Lookalike Architecture Trap:** Assuming a chain storefront,
  generic Soviet/suburban apartment block, or standard highway sign is unique
  without checking surrounding background geometry.
- **Caption Anchoring:** Believing the filename, tweet text, or news headline
  naming a city/date before checking whether the visual evidence actually
  matches that place.
- **Mirrored Image Misorientation:** Computing the wrong compass bearing or
  country driving side because the image was horizontally flipped.
- **Focal Length Illusion:** Telephoto lenses compress background distance
  dramatically, making distant mountains/towers appear right behind foreground
  buildings on a map.
- **Stale Street View Mismatch:** Rejecting a correct location because a shop
  sign changed between the Street View capture year and the photo year — check
  permanent structural anchors (window spacing, rooflines, curbstones, poles)
  and historical Street View timestamps!
- **Reverse Search Zero Hits ≠ Original/Unique:** Cropped, filtered, rotated,
  video-screenshot, or newly captured media often returns zero reverse search
  matches even when widely posted elsewhere.

---

## 5. Access-Wall and Dead-End Fallbacks

- **Reverse image search blocked or returns zero hits:**
  1. Do NOT give up — pivot to **text-based visual clues** (transcribe any
     partial storefront/street text, search unique logo/product/transit names
     paired with language/region keywords).
  2. Crop out foreground clutter and search isolated architectural landmarks or
     signage separately.
  3. Use spatial-feature search (OpenStreetMap / Overpass / satellite visual
     scan along coastlines, rivers, or rail junctions).
- **No Google Street View coverage in target country/area:**
  - Fall back to Mapillary, KartaView, Yandex Panoramas, Baidu/Naver/Kakao
    Maps (regional), Wikimedia Commons geotagged photos, Flickr/tourist photos,
    real-estate listings, and YouTube dashcam/walking tours of the candidate
    street.
- **Low resolution / blurry text:**
  - Read structural letter shapes + language frequency rather than guessing;
    record uncertain characters explicitly with wildcards (`[?]`) and verify via
    candidate matching on maps/directories. Never "hallucinate" illegible text!
  - When blurry pixels match a multi-tier official `A2`/`A3` graphic (layout,
    colors, logos, typography) across multiple independent elements, retain
    `[?]` on the raw pixel observation while documenting the corroborated match
    explicitly as high-confidence `Inferred` supported by the official `A2`/`A3`
    template.
- **Operational passive API fallbacks (when primary endpoints time out):**
  - Overpass API timeout/502 → OpenStreetMap v0.6 bbox REST API (keep bbox span `≤0.01°` in dense cities to avoid `HTTP 400` node limits) + Photon (`photon.komoot.io`) when Nominatim returns `403` + OpenTopoMap when `tile.openstreetmap.org` returns `418`.
  - Google Earth lacks historical high-res satellite coverage → query **Esri World Imagery Wayback** (`waybackconfig.json` + WMTS tiles + metadata layers) for archival sub-meter captures (e.g., WorldView/QuickBird) and **AWS Terrarium 30 m DEM** tiles for quantitative 3D mountain skyline projection.
  - Wayback CDX 503/timeout → Wayback Availability API (`/wayback/available`).
  - YouTube auto-captions mangle foreign place names or drop secondary-language speech → extract the raw audio track via `ffmpeg -i <video> -vn -q:a 4 audio.mp3` and inspect/transcribe directly; when watch HTML is noisy, use YouTube oEmbed + `i.ytimg.com` thumbnails.

---

## 6. Verification Checklist

Before finalizing media, document, or location findings:
- [ ] Did I separate literal visual observations from geographic/temporal inferences?
- [ ] For exact coordinates, did I verify **≥3 independent geometric/visual landmarks** from the estimated camera viewpoint?
- [ ] Did I check whether the image/video could be mirrored, cropped, or repurposed from an earlier event?
- [ ] Are EXIF/PDF metadata fields treated as corroborating leads rather than tamper-proof truth?
- [ ] Does my precision level match my evidence (exact point vs. street vs. city vs. country)?

---

## 7. Open Sources, APIs, and Tools Toolbox

Concrete open endpoints, spatial query patterns, and local tools for visual
verification, geolocation, and chronolocation:

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Geocoding & Reverse Geocoding** | `https://photon.komoot.io/api/?q=<query>` (and `/reverse?lon=<lon>&lat=<lat>`)<br>`https://nominatim.openstreetmap.org/search?q=<query>&format=json` (custom `User-Agent`) | Key-free GeoJSON/JSON (`A4`); prefer Photon if Nominatim returns `403` |
| **OSM Feature & Proximity Queries** | `https://overpass-api.de/api/interpreter` (alt mirror: `https://overpass.kumi.systems/api/interpreter`)<br>Bbox fallback: `https://api.openstreetmap.org/api/0.6/map.json?bbox=<minLon>,<minLat>,<maxLon>,<maxLat>` | Key-free (`A4`); keep v0.6 bbox `≤0.01°` in dense cities to avoid `HTTP 400` |
| **Archival Satellite & 3D Terrain** | Esri Wayback index: `https://s3-us-west-2.amazonaws.com/config.maptiles.arcgis.com/waybackconfig.json`<br>Wayback tile: `https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/<release>/<z>/<y>/<x>`<br>AWS 30 m DEM: `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/<z>/<x>/<y>.png`<br>Topo tiles: `https://a.tile.opentopomap.org/<z>/<x>/<y>.png` | Key-free (`A3`/`A1`/`A4`): sub-meter historical imagery missing from Google Earth + 3D skyline DEM (`elev_m = R*256 + G + B/256 - 32768`) |
| **Geotagged Reference Photos** | `https://commons.wikimedia.org/w/api.php?action=query&list=geosearch&gscoord=<lat>\|<lon>&gsradius=500&gsnamespace=6&format=json` (custom `User-Agent`)<br>Street imagery: Google Street View, Mapillary, KartaView, Yandex Panoramas | Key-free (`A5` provenance; visual geometry match is `Derived`) |
| **Historical Hourly Weather (Chronolocation)** | `https://archive-api.open-meteo.com/v1/archive?latitude=<lat>&longitude=<lon>&start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&hourly=temperature_2m,cloud_cover,precipitation,snowfall` | Key-free JSON (`A4`): verifies overcast/rain/snow/temp back decades |
| **Video Metadata & Thumbnails** | `https://www.youtube.com/oembed?url=<video_url>&format=json`<br>`https://i.ytimg.com/vi/<video_id>/maxresdefault.jpg` (or `hqdefault.jpg`) | Key-free (`A2`); works even when full watch HTML is noisy |
| **Country Visual Clue References** | PlonkIt (`plonkit.net/guide`), GeoTips (`geotips.net`), Bollard/Pole/Plate visual guides | Open references for road markings, plates, utility poles, bollards |
| **Solar Geometry / Shadows** | SunCalc (`suncalc.org`), NOAA solar equations, or local Python `astral`/`pysolar` azimuth calculation | Computes solar azimuth & elevation for any `(lat, lon, UTC time)` |
| **Reverse Image Search Surfaces** | Google Lens / Images, Yandex Images (strong on Cyrillic/Eastern Europe/landmarks), Bing Visual Search, TinEye (exact earliest-crawl tracking) | Browser/interactive or API where available |

**Reusable Overpass QL proximity pattern** (find feature A within `300m` of feature B inside an area):
```text
[out:json][timeout:25];
area["name"="Lisboa"]->.a;
(node["tourism"="artwork"](area.a);)->.p1;
(way["building"]["name"~"Pavilhão",i](area.a)(around.p1:300););
out center;
```

**Local CLI & Python tools to leverage when installed:**
- `exiftool`, `ffprobe` / `ffmpeg` (keyframe extraction: `ffmpeg -i vid.mp4 -vf fps=1 frame_%03d.png`), `pdfinfo` / `pypdf`, `tesseract` (OCR), `zbarimg` (QR/barcode), `yt-dlp`, Python `Pillow` (high-zoom cropping/flipping/contrast enhancement).
