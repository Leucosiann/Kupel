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
  - **ICAO 24-bit Mode-S hex** (6 hex chars, e.g., `4bb281`): Assigned in national country blocks (`A00000–AFFFFF` U.S., `4B8000–4BFFFF` Turkey, `400000–43FFFF` UK, `3C0000–3FFFFF` Germany, `AE0000–AFFFFF` U.S. military subset). Note: FAA **PIA** (Privacy ICAO Address) temporarily rotates hex codes for eligible U.S. private jets!
  - **Registration / Tail number** (e.g., `N...` U.S., `TC-...` Turkey, `G-...` UK, `VP-B`/`M-` offshore registries) can be re-registered to a different airframe—anchor to **MSN (Manufacturer Serial Number)** when linking across years.
  - **Callsign / Flight number** (e.g., `THY1`, `THY5CQ`) is operational and changes per flight or uses alphanumeric ATC callsigns distinct from commercial flight numbers.
- **Maritime Identifiers:**
  - **IMO number (`IMO` + 7 digits):** Permanent to the ship's **hull** for life (never changes on rename or reflag). Verify the deterministic check digit: `(d1*7 + d2*6 + d3*5 + d4*4 + d5*3 + d6*2) % 10 == d7`.
  - **MMSI (9 digits):** **Mutable**—changes whenever the ship reflags! First 3 digits encode the **MID (Maritime Identification Digits)** flag state (e.g., `271` Turkey, `230` Finland, `351–357`/`370–374` Panama, `538` Marshall Islands, `636`/`637` Liberia; `00MIDxxxx` = coast station).

### Step 2 — Query Open Aviation Telemetry & Registry Mirrors (`A4`)
- **Live Unfiltered Community ADS-B (2 independent feeds):**
  - **`adsb.lol` API v2:** Query `/v2/hex/<hex>`, `/v2/reg/<reg>`, `/v2/callsign/<cs>`, `/v2/lat/<lat>/lon/<lon>/dist/<nm>` (up to `250` nm), or specialized feeds `/v2/mil` (military), `/v2/ladd` (FAA LADD-restricted aircraft visible on open community receivers), `/v2/pia` (Privacy ICAO addresses). Response array key is `"ac"`.
  - **`opendata.adsb.fi` API v2:** Independent open mirror supporting `/api/v2/icao/<hex>`, `/api/v2/registration/<reg>`, `/api/v2/callsign/<cs>`, `/api/v2/mil` (array key `"ac"`), and `/api/v2/lat/<lat>/lon/<lon>/dist/<nm>` (note: radius endpoint returns array key **`"aircraft"`**!).
  - **`OpenSky Network`:** Bounding-box live state vectors via `/api/states/all?lamin=<>&lomin=<>&lamax=<>&lomax=<>` (includes `icao24`, `callsign`, `origin_country`, lat/lon, barometric/geometric altitude, velocity, track, `on_ground`).
- **Aircraft, Route & Airport Lookups (`A4`):**
  - Query **`hexdb.io`**: `/api/v1/aircraft/<icao24>` (Mode-S → registration, ICAO type, manufacturer, registered owner), `/api/v1/route/icao/<CALLSIGN>` (route pair + `updatetime`), and `/api/v1/airport/icao/<ICAO>`.
  - **Data-hygiene warning:** Aggregator airport/aircraft tables can lag behind renames or sales (e.g., `hexdb.io` still labels `LTFM` as `"Istanbul Ataturk Airport"` instead of `"Istanbul Airport"`!). Cross-check against **OurAirports** open CSV or official AIP/CAA registries (`A1`).

### Step 3 — Query Open Maritime AIS, Vessel Metadata & Ports (`A1` / `A4`)
- **Vessel Identity & Reflag History:** Fetch `https://www.vesselfinder.com/vessels/details/<IMO>` (`A4` public HTML) for vessel name, IMO, current MMSI, flag state, ship type, and build year—compare MMSI MID against historical flag records (e.g., *Ever Given* `IMO 9811000` moved from Panama MMSI `353136000` to Liberia MMSI `636026627`).
- **Live Open Government AIS (`A1` — Baltic / Finnish Waters):** Query Finland's **Digitraffic Marine AIS API** (`https://meri.digitraffic.fi/api/ais/v1/vessels/<mmsi>`, `/vessels`, and `/locations?from=<epoch_ms>`) passing headers `Accept-Encoding: gzip` and a custom `Digitraffic-User: <AppName/Ver>`.
- **Port & Coastal Reference Data:** Resolve 5-character **UN/LOCODE** port identifiers (e.g., `TRIST`, `FIHEL`, `NLRTM`) via the open UN/LOCODE CSV mirror (`raw.githubusercontent.com/datasets/un-locode/main/data/code-list.csv`) when `service.unece.org` enforces Cloudflare `403`.

### Step 4 — Ownership Reality Check & Physical Corroboration (`Inferred` → Verify)
- **Registered Owner ≠ Beneficial Operator/Passenger:**
  - Aviation: Corporate/private jets are frequently registered to U.S. **owner trustees** (Bank of Utah, TVPX, Wilmington Trust), leasing companies (AerCap, SMBC), or charter fleets (NetJets, VistaJet). Seeing a jet land at Airport X does **not** prove a specific individual was aboard!
  - Maritime: Ships are commonly held by **one-ship SPVs** in Panama/Liberia/Marshall Islands while operated by a separate commercial manager, ISM manager, and P&I insurer. Pivot the owning/managing company into [organizations.md](organizations.md).
- **AIS / ADS-B Anomaly & Dark-Activity Checks:**
  - **GNSS / AIS spoofing:** Look for impossible speed jumps, circular "crop-circle" track rings, vessels plotting inland on dry land, or `alt_baro` vs. `alt_geom` divergence + `nac_p` / `nic` accuracy drop on ADS-B.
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
- **Trusting Self-Reported AIS `destination` & `eta` Fields:** Ship crews type AIS `destination` manually in free text (`FOR ORDERS`, typos, stale prior ports, or deliberately vague strings)—treat it as `A5`/`A2` self-declaration, never confirmed port arrival.
- **Aggregator Stale Metadata (`hexdb.io` / crowd databases):** Aircraft ownership transfers, re-registrations, and airport renames (e.g., `LTFM` mislabeled as Atatürk) frequently lag in community databases; verify against `A1` national registries or current AIPs.
- **Confusing Terrestrial Blind Spots with Intentional "Going Dark":** Mid-ocean or low-altitude signal loss is normal for terrestrial ADS-B/AIS; satellite ADS-B/AIS is largely commercial/paywalled.

---

## 5. Access-Wall and Dead-End Fallbacks

- **FAA Registry (`registry.faa.gov`) returns `HTTP 403` (Akamai) or `api.airplanes.live` returns `403`:** Pivot immediately to key-free **`adsb.lol`** + **`opendata.adsb.fi`** + **`hexdb.io`** + `search_web` (`site:registry.faa.gov "<N-number>"` or ICAO24 hex in quotes), logging direct FAA HTTP as `Blocked (WAF)`.
- **Global historical flight tracks or global satellite AIS are paywalled (Flightradar24, FlightAware, MarineTraffic, Spire, Equasis login wall, Global Fishing Watch `401` without free token):** Log exact paywall/auth limits (`Blocked`), maximize open regional feeds (`Digitraffic` for Baltic, `OpenSky`/`adsb.lol`/`adsb.fi` live), and corroborate past movements via port-authority call lists, local shipspotter/planespotter photos (`media-and-location.md`), news/sanctions bulletins, and Wayback snapshots.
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
| **Live Open ADS-B (Primary)** | `https://api.adsb.lol/v2/hex/<hex>`, `/v2/reg/<reg>`, `/v2/callsign/<cs>`<br>`https://api.adsb.lol/v2/lat/<lat>/lon/<lon>/dist/<nm>`<br>Feeds: `/v2/mil`, `/v2/ladd`, `/v2/pia` | Key-free JSON (`A4`): unfiltered community ADS-B/MLAT; array key `"ac"` |
| **Live Open ADS-B (Mirror)** | `https://opendata.adsb.fi/api/v2/icao/<hex>`, `/registration/<reg>`, `/callsign/<cs>`, `/mil`<br>`https://opendata.adsb.fi/api/v2/lat/<lat>/lon/<lon>/dist/<nm>` | Key-free JSON (`A4`): independent mirror (`"ac"` key, except `/lat/...` uses `"aircraft"`) |
| **OpenSky Live State Vectors** | `https://opensky-network.org/api/states/all?lamin=<>&lomin=<>&lamax=<>&lomax=<>` | Key-free JSON (`A4`): live bbox vectors; historical `/flights/*` requires auth/quota |
| **Aircraft, Airport & Routes** | `https://hexdb.io/api/v1/aircraft/<icao24>`<br>`https://hexdb.io/api/v1/airport/icao/<ICAO>`, `/route/icao/<CALLSIGN>` | Key-free JSON (`A4`): fast lookup; cross-check stale airport/owner names |
| **Open Airport Dataset** | `https://davidmegginson.github.io/ourairports-data/airports.csv` | Key-free CSV (`A4`): authoritative global ICAO/IATA airport coordinates |
| **Open Baltic / Finnish AIS** | `https://meri.digitraffic.fi/api/ais/v1/vessels/<mmsi>` (also `/vessels`, `/locations?from=<epoch_ms>`) | Key-free gzip JSON (`A1` Fintraffic): pass `Accept-Encoding: gzip` + `Digitraffic-User: <App/Ver>` |
| **Global Vessel Identity** | `https://www.vesselfinder.com/vessels/details/<IMO>` | Key-free HTML (`A4`): vessel name, IMO, current MMSI, type, build year, flag state |
| **UN/LOCODE Port Codes** | `https://raw.githubusercontent.com/datasets/un-locode/main/data/code-list.csv` | Key-free CSV (`A4` mirror of `A1` UNECE): fallback when `service.unece.org` returns `403` |
| **Auth / WAF-Gated Portals** | `registry.faa.gov` (`403` Akamai), `airplanes.live` (`403`), `Global Fishing Watch v3` (`401` free token), `Equasis` (login), `MarineTraffic`/`FR24` (paywall) | Pivot to open APIs above + `search_web`; log gates `Blocked` |

**Local tools to leverage when installed:** `curl --compressed`, Python (`urllib`, `gzip`, `json`, `csv`) for IMO check-digit validation, ICAO24 hex/MID decoding, and Haversine distance/speed sanity checks. See [local-tools.md](local-tools.md).
