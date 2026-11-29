# Transport and Telemetry Module (Archetype: Structural / Geospatial)

Load this module when the seed or pivot involves aircraft (tail/registration
number, ICAO 24-bit Mode-S hex, callsign, ADS-B position, airport ICAO/IATA),
maritime vessels (IMO number, MMSI, call sign, vessel name, AIS position, flag
state, UN/LOCODE port), or open aviation/maritime movement verification.

> **Core Epistemic Rule:** Community ADS-B and AIS feeds are **volatile live
> broadcasts (`A4` unless from an official national agency like Finnish
> Digitraffic `A1`)** that can be spoofed, jammed, dark/switched off, or
> delayed. Always verify **permanent hull/airframe identifiers** (aircraft
> MSN/c/n + ICAO24 hex; ship **IMO 7-digit number**) separately from mutable
> identifiers (callsigns, tail registrations, ship names, and **MMSI**, which
> changes whenever a vessel changes flag!).

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Aircraft tail/registration (`N628TS`, `TC-LTA`, `G-XXXX`),
ICAO 24-bit hex (`a835af`, `4bb281`), flight callsign (`THY1`), airport
ICAO/IATA (`LTFM`/`IST`, `KJFK`), ship IMO number (`IMO 9811000`), MMSI
(`636026627`, `230992580`), vessel name, UN/LOCODE port code (`TRIST`,
`FIHEL`), or geographic coordinates/airspace/strait of interest.

**Core questions answered:**
- Which exact airframe or hull corresponds to a registration, ICAO24 hex, callsign, IMO, or MMSI (and is the ID structurally valid)?
- What is the live observable position, altitude/speed/heading, squawk, or destination in open ADS-B / AIS feeds (and where are the receiver coverage limits)?
- Who is the registered owner, operator, manager, or flag state—and is the entity a **trustee, lessor, charter broker, or flag-of-convenience shell** rather than the beneficial user?
- Does independent non-telemetry evidence (port calls, satellite imagery, NOTAMs, weather, corporate filings) corroborate or contradict a reported position or AIS/ADS-B gap?

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — Validate & Decode Permanent vs. Mutable Identifiers (`Derived`)
Always validate format and checksums locally before querying external APIs:
- **Aviation Identifiers:**
  - **ICAO 24-bit Mode-S hex** (6 hex chars, e.g., `4bb281`): Assigned in national country blocks (`A00000–AFFFFF` U.S., with `A00001–ADF7C7` deterministically decoding to U.S. `N`-numbers via the ICAO Annex 10 base-offset algorithm and `AE0000–AFFFFF` U.S. military; `4B8000–4BFFFF` Turkey, `400000–43FFFF` UK, `3C0000–3FFFFF` Germany). Note: FAA **PIA** (Privacy ICAO Address) temporarily rotates hex codes for eligible U.S. private jets!
  - **Registration / Tail number** (e.g., `N...` U.S., `TC-...` Turkey, `G-...` UK, `VP-B`/`M-` offshore registries) can be re-registered to a different airframe—anchor to **MSN (Manufacturer Serial Number)** when linking across years.
  - **Callsign / Flight number** (e.g., `THY1`, `THY5JH`) is operational and changes per flight or uses alphanumeric ATC callsigns distinct from commercial flight numbers.
- **Maritime Identifiers:**
  - **IMO number (`IMO` + 7 digits):** Permanent to the ship's **hull** for life (never changes on rename or reflag). Verify the deterministic check digit: `(d1*7 + d2*6 + d3*5 + d4*4 + d5*3 + d6*2) % 10 == d7`.
  - **MMSI (9 digits):** **Mutable**—changes whenever the ship reflags! First 3 digits encode the **MID (Maritime Identification Digits)** flag state (e.g., `271` Turkey, `230` Finland, `276` Estonia, `351–357`/`370–374` Panama, `538` Marshall Islands, `636`/`637` Liberia; `00MIDxxxx` = coast station; full MID reference via Wikipedia API `Maritime_identification_digits`).

### Step 2 — Query Open Aviation Telemetry & Registry Mirrors (`A4` / `A1`)
- **Live Unfiltered Community ADS-B (2+ independent feeds — watch unit & schema differences!):**
  - **`adsb.lol` API v2:** Query `/v2/hex/<hex>`, `/v2/reg/<reg>`, `/v2/callsign/<cs>`, `/v2/lat/<lat>/lon/<lon>/dist/<nm>` (up to `250` nm), or `/v2/mil`, `/v2/ladd`, `/v2/pia`. Response uses array key `"ac"`, count `"total"`, `now` in **epoch ms**, altitude in **feet** (`alt_baro == "ground"` when grounded), `gs` in **knots**. *(Rate limit: `500/day` in `x-ratelimit-*` headers; if Python `urllib` hits IPv6/TLS handshake timeouts on Windows, retry over IPv4 via `curl -4`.)*
  - **`opendata.adsb.fi` API v2:** Independent open mirror supporting `/api/v2/icao/<hex>`, `/api/v2/registration/<reg>`, `/api/v2/callsign/<cs>`, `/api/v2/mil` (keys `"ac"`, `"total"`, `now` int ms) and `/api/v2/lat/<lat>/lon/<lon>/dist/<nm>` (note schema differences on radius endpoint: array key **`"aircraft"`**, count **`"resultCount"`**, and `now` in **float epoch seconds**!).
  - **`OpenSky Network`:** Bounding-box live state vectors via `/api/states/all?lamin=<>&lomin=<>&lamax=<>&lomax=<>` (returns 17-element positional arrays: `s[7]`/`s[13]` altitude in **meters**, `s[8]` boolean `on_ground`, `s[9]` velocity in **m/s**). *(Note: legacy `/api/metadata/aircraft/icao/<hex>` is **`410 Gone`**.)*
- **Aircraft, Route & Airport Lookups (`A1` / `A4`):**
  - Query **`hexdb.io`**: `/api/v1/aircraft/<icao24>` (Mode-S → registration, ICAO type, manufacturer, registered owner), `/api/v1/route/icao/<CALLSIGN>` (always check `updatetime`—cached alphanumeric callsign routes can be months stale!), and `/api/v1/airport/icao/<ICAO>`.
  - **FAA Civil Aviation Registry (`A1`):** A standard passive `GET` (`registry.faa.gov/AircraftInquiry/Search/NNumberResult?nNumberTxt=<N>`) with a clean custom UA may succeed (`200`), whereas `HEAD`/`curl -I` often hits `403 AkamaiGHost`.
  - **Airport data-hygiene warning:** Aggregator tables diverge—e.g., `hexdb.io` mislabels `LTFM` as `"Istanbul Ataturk Airport"` (stale name) while preserving the exact ARP coordinates, whereas **OurAirports** (`A4`) has the right name (`İstanbul Airport`) but shifts coordinates ~`1.66 km` west of the official DHMİ AIP ARP. Verify against `A1` national AIPs when <2 km precision matters!

### Step 3 — Query Open Maritime AIS, Vessel Metadata & Ports (`A1` / `A4`)
- **Vessel Identity & Reflag History (`A4` + `A3` Wayback Pivot):** Fetch `https://www.vesselfinder.com/vessels/details/<IMO>` (`A4` public HTML) for vessel name, IMO, current MMSI, flag state, ship type, and build year. To verify historical **reflagging / MMSI / callsign mutations** key-free, pull **Wayback CDX + `id_` snapshots** of that exact `vesselfinder.com/vessels/details/<IMO>` URL (`A3 of A4` — e.g., *Ever Given* `IMO 9811000` moved from Panama `MMSI 353136000`/`H3RC` to Liberia `MMSI 636026627`/`A8AB9`).
- **Live Open Government AIS (`A1` — Baltic / Finnish Waters):** Query Finland's **Digitraffic Marine AIS API** (`https://meri.digitraffic.fi/api/ais/v1/vessels/<mmsi>`, `/vessels`, and `/locations?from=<epoch_ms>`):
  - **Required headers & gzip:** Must pass `Accept-Encoding: gzip` (omitting it returns **`HTTP 406`**) and `Digitraffic-User: <App/Ver>`. Python `urllib` does not auto-decompress gzip—call `gzip.decompress()` (or use `curl --compressed`).
  - **Schema & binary AIS encodings:** `/locations?from=<epoch_ms>` returns GeoJSON `FeatureCollection` (`coordinates: [lon, lat]`, `timestampExternal` ms; `/locations/<mmsi>` returns **`404`**!). On `/vessels/<mmsi>`, `draught` is in **decimeters** (`70` = `7.0 m`), `referencePointA+B` = LOA and `C+D` = beam, and `eta` is a **packed 20-bit AIS Type-5 integer** (`month=(x>>16)&0xF`, `day=(x>>11)&0x1F`, `hour=(x>>6)&0x1F`, `min=x&0x3F`).
- **Port & Coastal Reference Data:** Resolve 5-character **UN/LOCODE** port identifiers (e.g., `EEVAN`, `FIHEL`, `TRIST`) via the open UN/LOCODE CSV mirror (`raw.githubusercontent.com/datasets/un-locode/main/data/code-list.csv`, where `Country` and `Location` are separate columns and coords use `DDMM[N/S] DDDMM[E/W]`) when `service.unece.org` enforces Cloudflare `403`.

### Step 4 — Ownership Reality Check & Physical Corroboration (`Inferred` → Verify)
- **Registered Owner ≠ Beneficial Operator/Passenger:**
  - Aviation: Corporate/private jets are frequently registered to U.S. **owner trustees** (Bank of Utah, TVPX, Wilmington Trust), single-purpose LLCs, leasing companies (AerCap, SMBC), or charter fleets (NetJets, VistaJet). Seeing a jet land at Airport X does **not** prove a specific individual was aboard!
  - Maritime: Ships are commonly held by **one-ship SPVs** in Panama/Liberia/Marshall Islands while operated by a separate commercial manager, ISM manager, and P&I insurer. Pivot the owning/managing company into [organizations.md](organizations.md).
- **AIS / ADS-B Anomaly & Dark-Activity Checks:**
  - **GNSS / AIS spoofing:** Look for impossible speed jumps, circular "crop-circle" track rings, vessels plotting inland on dry land, or severe `alt_baro` vs. `alt_geom` divergence paired with `nac_p` / `nic` accuracy drop on ADS-B. *(Note: normal barometric pressure offsets like `QNH 1024 hPa` vs. standard `1013.25 hPa` naturally create ~`+300–350 ft` `alt_geom − alt_baro` deltas—check `nav_qnh` before flagging spoofing!)*
  - **Coverage gap ≠ intentional transponder shutoff:** Open terrestrial ADS-B/AIS receivers have blind spots over oceans, deserts, mountainous terrain, and regions with sparse volunteer feeders—confirm local receiver coverage before inferring a "dark" flight or voyage!

---

## 3. High-Value Pivot Outputs

| Observed Fact in `transport-telemetry` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Aircraft registered owner/trustee, ship ISM manager, or one-ship SPV | Corporate registry, UBO/PSC, parent/sanctions links | [organizations.md](organizations.md) |
| Flight/vessel photo, satellite pass, port berth, or landmark check | Visual confirmation of hull/tail, berth & weather chronolocation | [media-and-location.md](media-and-location.md) |
| Deleted charter listing, historical fleet/registry page, old tail/IMO bio | Wayback `id_` recovery of historical owner/operator claims | [archives-historical.md](archives-historical.md) |
| Non-English CAA aircraft registry, port authority, or maritime bulletin | Native-language registry & port-notice search | [multilingual-search.md](multilingual-search.md) |

---

## 4. Common Traps and False Positives

- **Absence from Live ADS-B/AIS ≠ Aircraft Grounded or Ship Scrapped:** Empty `ac: []` on `adsb.lol`/`adsb.fi` only means the aircraft is not currently airborne inside open terrestrial receiver coverage at that instant—it is a bounded snapshot (`Partial` in space & time), never proof of inactivity.
- **Confusing MMSI with Permanent Hull Identity:** Tracking only an old MMSI misses the vessel completely after a reflagging; always anchor maritime queries to the permanent 7-digit **IMO** number.
- **Treating Owner Trustee or Lessor as the Actual User:** Attributing a Bank of Utah or Wilmington Trust registration (or charter/fractional tail) directly to a passenger without corroboration.
- **Trusting Self-Reported AIS `destination` & `eta` Fields:** Ship crews type
  AIS `destination` manually in free text (`FOR ORDERS`, typos, stale prior
  ports, or **bidirectional ferry/shuttle strings** like `EEVAN<>FIHEL` /
  `EEVAN-FIHEL` that contain valid UN/LOCODEs yet remain directionally
  ambiguous without `COG`/bearing/ETA triangulation)—treat it as `A2`/`A5`
  self-declaration relayed by the telemetry carrier, never confirmed arrival.
- **Aggregator Stale Metadata (`hexdb.io` / crowd databases):** Aircraft ownership transfers, re-registrations, and airport renames (e.g., `LTFM` mislabeled as Atatürk) frequently lag in community databases; verify against `A1` national registries or current AIPs.
- **Confusing Terrestrial Blind Spots with Intentional "Going Dark":** Mid-ocean or low-altitude signal loss is normal for terrestrial ADS-B/AIS; satellite ADS-B/AIS is largely commercial/paywalled.

---

## 5. Access-Wall and Dead-End Fallbacks

- **FAA Registry (`registry.faa.gov`) returns `HTTP 403` (Akamai on `HEAD`/default `curl`) or `api.airplanes.live` returns `403`:** Try a single passive `GET` with a clean custom UA (or pivot immediately to key-free **`adsb.lol`** + **`opendata.adsb.fi`** + **`hexdb.io`** + `search_web` `site:registry.faa.gov "<N-number>"`), logging WAF blocks as `Blocked (WAF)`.
- **Global historical flight tracks or global satellite AIS are paywalled (Flightradar24, FlightAware, MarineTraffic, Spire, Equasis login wall, Global Fishing Watch `401` without free token):** Note that `equasis.org/EquasisWeb/restricted/ShipInfo?...` returns **`HTTP 200` (soft login shell)** rather than `401`/`403`—inspect body text before assuming success! Log exact paywall/auth limits (`Blocked`), maximize open regional feeds (`Digitraffic` for Baltic, `OpenSky`/`adsb.lol`/`adsb.fi` live), and corroborate past movements/flags via **Wayback `id_` snapshots of `vesselfinder.com/vessels/details/<IMO>`**, port-authority call lists, planespotter/shipspotter photos (`media-and-location.md`), and sanctions bulletins.
- **`myshiptracking.com`, `service.unece.org`, or `itu.int/mmsapp` returns `403`/TCP reset:** Use **`vesselfinder.com/vessels/details/<IMO>`**, open **UN/LOCODE GitHub CSV**, and `search_web` for IMO/MMSI/callsign corroboration.

---

## 6. Verification Checklist

Before finalizing aviation or maritime findings:
- [ ] Did I validate the permanent ID (**IMO 7-digit checksum** for ships; **ICAO24 hex / MSN** for aircraft) and separate it from mutable callsigns, tail numbers, or MMSI?
- [ ] Did I record exact **UTC timestamp** and **receiver/geographic coverage boundaries** for every live ADS-B or AIS observation?
- [ ] Did I check whether the registered owner is a **trustee, lessor, charter operator, or one-ship SPV** rather than assuming beneficial control or passenger presence?
- [ ] Did I check for **GNSS/AIS spoofing indicators** and terrestrial coverage gaps before alleging intentional "dark" operation?
- [ ] Are paywalled historical track/satellite-AIS archives logged explicitly as `Blocked (paywall/login)` rather than treated as zero movement?

---

## 7. Open Sources, APIs, and Tools Toolbox

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Live Open ADS-B (Primary)** | `https://api.adsb.lol/v2/hex/<hex>`, `/v2/reg/<reg>`, `/v2/callsign/<cs>`<br>`https://api.adsb.lol/v2/lat/<lat>/lon/<lon>/dist/<nm>`<br>Feeds: `/v2/mil`, `/v2/ladd`, `/v2/pia` | Key-free JSON (`A4`): array `"ac"`, `now` ms, ft/kt, `500/day` limit (`curl -4` on TLS timeout) |
| **Live Open ADS-B (Mirror)** | `https://opendata.adsb.fi/api/v2/icao/<hex>`, `/registration/<reg>`, `/callsign/<cs>`, `/mil`<br>`https://opendata.adsb.fi/api/v2/lat/<lat>/lon/<lon>/dist/<nm>` | Key-free JSON (`A4`): `/lat/...` uses `"aircraft"`, `"resultCount"`, `now` float sec (others: `"ac"`, `"total"`, ms) |
| **OpenSky Live State Vectors** | `https://opensky-network.org/api/states/all?lamin=<>&lomin=<>&lamax=<>&lomax=<>` | Key-free JSON (`A4`): 17-elem array (m, m/s, bool `on_ground`); `/api/metadata/aircraft/` is `410 Gone` |
| **Aircraft, Airport & Routes** | `https://hexdb.io/api/v1/aircraft/<icao24>`<br>`https://hexdb.io/api/v1/airport/icao/<ICAO>`, `/route/icao/<CALLSIGN>` | Key-free JSON (`A4`): fast lookup; check `updatetime` on routes & cross-check stale airport names |
| **Open Airport Dataset** | `https://davidmegginson.github.io/ourairports-data/airports.csv` | Key-free CSV (`A4`): well-maintained open airport dataset (verify official ARP against `A1` AIP if <2 km matters) |
| **Open Baltic / Finnish AIS** | `https://meri.digitraffic.fi/api/ais/v1/vessels/<mmsi>` (also `/vessels`, `/locations?from=<epoch_ms>`) | Key-free gzip JSON (`A1` Fintraffic): `Accept-Encoding: gzip` (`406` without!) + `Digitraffic-User`; `/locations/<mmsi>` is `404`; `draught` dm, 20-bit `eta` |
| **Global Vessel Identity & Reflags** | `https://www.vesselfinder.com/vessels/details/<IMO>`<br>Historical flags: Wayback `id_` captures of same URL | Key-free HTML (`A4` / `A3`): vessel name, IMO, current & historical MMSI, callsign, type, build year, flag |
| **UN/LOCODE & ITU MID Tables** | `https://raw.githubusercontent.com/datasets/un-locode/main/data/code-list.csv`<br>`https://en.wikipedia.org/w/api.php?action=parse&page=Maritime_identification_digits&prop=wikitext&format=json` | Key-free (`A4` mirrors of `A1` UNECE/ITU): `Country`+`Location` split cols, `DDMMN DDDMME` coords |
| **Auth / WAF-Gated Portals** | `registry.faa.gov` (`403` Akamai on `HEAD`; passive `GET` may work), `airplanes.live` (`403`), `GFW v3` (`401`), `Equasis` (`200` soft login shell), `MarineTraffic`/`FR24` (paywall) | Pivot to open APIs above + Wayback + `search_web`; log gates `Blocked` |

**Local tools to leverage when installed:** `curl -4 --compressed`, Python (`urllib`, `gzip`, `json`, `csv` — run `check_tools.py --family transport --json`) for IMO check-digit validation, ICAO24↔N-number/MID decoding, 20-bit AIS ETA unpacking, and Haversine/bearing sanity checks. See [local-tools.md](local-tools.md).
