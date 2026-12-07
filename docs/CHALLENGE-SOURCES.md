# OSINT Challenge Sources for Kupel Evaluation

Snapshot: 2026-11-30. Links were checked against the live pages listed below. Volumes are the counts published by each source at that time; they will drift.

Use this page to pick **external test cases**, not to replace the live domain evaluations in `VALIDATION.md`. A challenge is useful for Kupel only when it has a verifiable answer, permits passive research, and does not forbid AI assistance.

## Selection rules

1. **Published ground truth.** Prefer packs with answers or official writeups; otherwise the run cannot be graded.
2. **Passive by design.** No login attempts, password resets, contact with subjects, or active scanning.
3. **Self-paced where possible.** Live scoreboards create time pressure and rule ambiguity; use them only when their rules allow the tooling.
4. **No AI ban.** Maltego's community CTF explicitly prohibits AI agents; it is excluded from Kupel testing.
5. **Record the source and evidence tier.** A correct guess without a verifiable chain is not a pass.

## Static packs with ground truth

| Source | Volume | Format | Cost / access | Best Kupel modules | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Gralhix OSINT Exercises](https://gralhix.com/list-of-osint-exercises/) | 30+ numbered exercises, plus [bonus challenges](https://gralhix.com/bonus-osint-challenges/) | Image, video, audio, text, documents; 1–4 tasks each | Free; no login | `media-and-location`, `archives-historical`, `multilingual-search`, `transport-telemetry` | Full walkthroughs published. Newer exercises have fewer spoilers. Difficulty is rated per task, not per page. |
| [Bellingcat Challenge](https://challenge.bellingcat.com/) | 117 puzzles | Geolocation, chronolocation, satellite imagery, audio, transport, munitions, image verification, historic research | Free; puzzle pages reachable without login | `media-and-location`, `archives-historical`, `transport-telemetry` | Only 12 puzzles carry a level tag (6 Beginner, 6 Expert); the other 105 are unlabeled. In-platform answer checks; Discord threads and community writeups help verify methods, but there is no single public answer key. |
| [DIVER OSINT CTF official writeups](https://github.com/diver-osint-ctf/writeups) | 114 challenges: 2024 (35), 2025 (41), SWIMMER 2026 (38) | Challenge files, statements and official solutions | Free; GitHub | `organizations`, `media-and-location`, `transport-telemetry`, `financial-crypto`, `archives-historical` | Real-world oriented: public spending, company records, sanctions vessels, history, imagery, crypto. Many writeups are Japanese, but challenge statements and answers are verifiable. |
| [Hacktoria contracts](https://hacktoria.com/) | 53 contracts (21 easy, 21 medium, 11 hard) | Downloadable story-driven ZIPs | Free; Discord account for badges/events | `media-and-location`, `transport-telemetry`, `selectors-and-people`, `archives-historical`, `organizations` | Categories include geolocation, forensics, maritime, internet, social, logic and data. No public answer key; Discord support and badge validation. |
| [SEINT OSINT quizzes](https://github.com/seintpl/osintquiz) | 2021, 2022, 2023, 2024 and spring 2025 archives | Multi-stage puzzles; next archive unlocked with an MD5 of the previous answer | Free; GitHub | `media-and-location`, `archives-historical`, `multilingual-search` | Tests chained reasoning and hash handling. Some stages depend on third-party sites and may rot. |
| [Sourcing.Games](https://sourcing.games/) | 43 numbered games | People search, URL manipulation, source inspection, ciphers, record pivots | Free; some levels require an account | `selectors-and-people`, `archives-historical`, `infrastructure` | Built for recruiters/sourcers; strong username and public-record pivots. Older levels can break when sites change. |
| [TryHackMe OSINT rooms](https://tryhackme.com/room/ohsint) | 6 rooms: OhSINT, Sakura, Searchlight IMINT, Geolocating Images, Google Dorking, SoMeSINT | Guided rooms with in-platform answer checks | Free account; some rooms may require a subscription | `selectors-and-people`, `media-and-location`, `archives-historical`, `financial-crypto`, `infrastructure` | Sakura covers image metadata, username pivots, GitHub history and wallet tracing; SoMeSINT covers SOCMINT and Wayback. |
| [LinusKay OSINT challenges](https://github.com/LinusKay/osint-challenges) | 4 challenges | Image geolocation, IP camera, transport, business storefronts | Free; GitHub | `media-and-location`, `infrastructure` | Each folder contains files and a solution. Small but clean benchmark set. |
| [HiroNewf OSINT challenges](https://github.com/HiroNewf/OSINT-Challenges) | 10 challenges | Text-and-image research chains across people, companies, parks, games and records | Free; GitHub | `selectors-and-people`, `organizations`, `media-and-location` | Answers are in collapsible sections. Good for multi-hop open-web reasoning. |
| [picoCTF OSINT path](https://picoctfsolutions.com/paths/osint) | 8 curated challenges | Redaction, metadata, geolocation, pcap, credentials | Free; third-party curation of official picoCTF/picoGym challenges | `media-and-location`, `breaches-and-exposure`, `infrastructure` | Supplementary rather than a full OSINT investigation suite; mostly file/forensics pivots. |

## Published versus inferred difficulty

Only Gralhix and Hacktoria rate individual cases; TryHackMe exposes a room-level badge; Bellingcat tags just 12 of its 117 puzzles. Everywhere else, the tier is inferred from category, format and expected time budget. Do not compare labels across sources: a Hacktoria "Hard" and a Bellingcat "Expert" test different skills.

| Source | Published label | Scale / distribution | Practical reading |
| :--- | :--- | :--- | :--- |
| Gralhix | Yes, per task | Easy / Medium / Hard, separately for beginners and experts | Most precise scale here. #031 is all Easy; #032 is Medium/Hard for beginners and Easy/Medium for experts. |
| Bellingcat | Partial | 6 Beginner, 6 Expert, 105 unlabeled | Labeled cases are safe anchors; unlabeled cases range from moderate to very hard. |
| Hacktoria | Yes | Easy 21, Medium 21, Hard 11 | Section headings are authoritative. |
| DIVER | No | Category-based | `introduction` is beginner; `geo`, `company`, `military` and `transportation` are intermediate to advanced. |
| TryHackMe | Yes, room-level | Easy / Medium / Hard on the room card | OhSINT and Geolocating Images are the entry points; Sakura, Searchlight and SoMeSINT come next. |
| Sourcing.Games | No | Occasional hint in the description | #4 is described as advanced; #15 is the first OSINT game. |
| SEINT | No | Difficulty rises inside each chain | Start at 2024 or 2025_spring; later stages assume the earlier chain. |
| picoCTF path | Yes | Easy / Medium per curated challenge | Path labels only; not a full investigation scale. |
| LinusKay | No | Mixed, four cases | Inspect the files before assigning a tier. |
| HiroNewf | No | Multi-hop, intermediate+ | Mostly research chains, not guided beginner puzzles. |
| UK CTF | No | "Open to all skill levels" | Difficulty varies by month. |
| OSINT Industries | No | "Progressive difficulty" | No per-challenge labels; the leaderboard adds time pressure. |
| Maltego | No | 100–300 points, progressive | Excluded: AI agents prohibited. |
| Trace Labs | Partial | Scoring categories from basic info to location | Beginners can score; experts chase high-value leads. Manual only. |
| Kase | No | Scenario-specific | Rosie Parker is marketed as "difficult"; there is no formal scale. |

## Difficulty buckets for test selection

### Beginner / smoke

- Gralhix: #031 (official: all Easy)
- Bellingcat: #63 Patina Pattern, #47 Small but Deadly, #39 Mummy's Little Helper, #21 Take You to the Beach, #11 Name that street!, #6 Fully Stocked (official Beginner)
- Hacktoria: The Handover, Naval Intrusion (official Easy)
- TryHackMe: OhSINT, Geolocating Images
- picoCTF: Password Profiler (Easy)
- DIVER: 2024 `introduction/246`

### Intermediate

- Gralhix: #032 (official Medium/Hard for beginners)
- Bellingcat: #117 Carbon Copy, #103 Peak Performance, #85 Trace the Call (unlabeled; audio raises the floor)
- Hacktoria: Undercover Fleet, The Listeners (official Medium)
- TryHackMe: Sakura, Searchlight IMINT, SoMeSINT
- DIVER: 2024 `geo/*`; 2025 `introduction/*`
- SEINT: 2024 first chain
- HiroNewf #4; LinusKay Church Chasing

### Advanced / expert

- Gralhix: tasks marked Expert on their page
- Bellingcat: #70 The Frozen North, #64 The High Shack, #55 Door to Nowhere, #50 Larger than you Think, #38 Denial of Provenance, #28 Hopping Around (official Expert)
- Hacktoria: A Strange File, Lost Down Under, Substation Bombing (official Hard)
- DIVER: 2025 `company`, `military` and `transportation`; later SWIMMER 2026 cases
- SEINT: later stages in each archive
- Bellingcat satellite, audio and munition series

### Live / unbounded

- UK CTF monthly: all levels, time pressure
- OSINT Industries weekly: progressive, no labels
- Trace Labs: real cases, manual and ethical use only
- Kase: paid full-chain scenarios

## Fresh and live sources

| Source | Cadence / volume | Cost / access | Use for Kupel? |
| :--- | :--- | :--- | :--- |
| [UK OSINT Community CTF](https://ctf.osint.uk/) | One investigation per month, released at 17:00 UK on the 1st | Free; account; `osintuk{answer}` flags | Yes, if the current rules and the organiser's stance allow AI assistance. Passive-only and evidence-led. Past writeups are embargoed for five days. |
| [OSINT Industries CTF](https://ctf.osint.industries/) | Weekly challenges, progressive difficulty, leaderboard | Free; account | Yes for practice; check the competition rules before submitting agent-produced flags. |
| [OSINT Combine public CTFs](https://www.osintcombine.com/training/capture-the-flag) | Occasional free public events; also paid organisation CTFs | Free events; registration via CTFd | Yes when an event is open; otherwise use past material if published. |
| [DIVER OSINT CTF](https://diverctf.org/en.html) | Annual online event; 2024/2025/SWIMMER 2026 writeups are public | Free | Yes, via the static GitHub writeups. Next full event: summer 2027. |
| [Maltego Community OSINT CTF](https://www.maltego.com/community-ctf) | 60 challenges per qualifier, team event | Free | **No.** The participation guidelines explicitly prohibit AI agents or systems from solving challenges or submitting flags. |
| [Trace Labs Search Party](https://tracelabs.org/initiatives/search-party/) | Periodic live CTF on real missing-persons cases | Free; registration and team required | **Manual/ethical use only.** Real people, passive recon, judge-verified leads; not a safe automated benchmark. |
| [Kase Scenarios](https://kasescenarios.com/) | Paid immersive scenarios; self-paced | Paid (e.g. $50 per scenario) | Method training only; answers are not public, so exact grading is limited. |
| [OSINT-FR CTF](https://ctf.challenge-osint.fr/) | French CTF platform with training and competition material | Free; registration | Optional; interface and content are primarily French. |

## Coverage by Kupel module

`Strong` means several cases exercise the module directly. `Partial` means the module appears but is not the main skill. `—` means no meaningful coverage found.

| Source | Infrastructure | Selectors / people | Media / location | Organizations | Archives | Breaches | Financial / crypto | Academic / legal | Transport |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Gralhix | Partial | Partial | Strong | Partial | Strong | — | Partial | Partial | Strong |
| Bellingcat | Partial | Partial | Strong | Partial | Strong | — | — | Partial | Strong |
| DIVER | Partial | Partial | Strong | Strong | Strong | Partial | Partial | Partial | Strong |
| Hacktoria | Partial | Strong | Strong | Partial | Partial | Partial | Partial | — | Strong |
| SEINT | — | Partial | Strong | — | Strong | — | Partial | — | Partial |
| Sourcing.Games | Partial | Strong | Partial | Partial | Partial | — | — | — | — |
| TryHackMe | Partial | Strong | Strong | Partial | Strong | Partial | Partial | — | Partial |
| LinusKay | Strong | — | Strong | Partial | — | — | — | — | Partial |
| HiroNewf | — | Strong | Strong | Partial | Partial | — | — | Partial | — |
| picoCTF | Partial | Partial | Partial | — | Partial | Strong | — | — | — |

The weak rows are real gaps, not a reason to skip evaluation: public challenge packs are image- and people-heavy. For `organizations`, `academic-legal-patents`, `breaches-and-exposure` and `financial-crypto`, the structured live evaluations already in `VALIDATION.md` remain the better test.

## Recommended first batch (fresh cases)

Run these blind: rename files, do not search challenge titles or walkthroughs before committing an answer, and keep the source URL for grading.

| # | Case | Source | Difficulty (label type) | Primary skill |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Gralhix #031 | Gralhix | Easy (official) | Records pivot from a giraffe photo; media/location |
| 2 | Gralhix #032 | Gralhix | Medium/Hard for beginners (official) | Airport terminal chronolocation; media/location |
| 3 | Bellingcat #117 "Carbon Copy" | Bellingcat | Unlabeled (inferred intermediate) | Image/historic research |
| 4 | Bellingcat #103 "Peak Performance" | Bellingcat | Unlabeled (inferred intermediate) | Terrain geolocation |
| 5 | Bellingcat #85 "Trace the Call" | Bellingcat | Unlabeled (inferred intermediate/advanced) | Audio analysis |
| 6 | DIVER 2024 `introduction/246` | DIVER writeups | Beginner category (inferred) | Street-level geolocation |
| 7 | DIVER 2025 `transportation/sanction` | DIVER writeups | Advanced category (inferred) | Vessel/transport/sanctions |
| 8 | Hacktoria "Naval Intrusion" | Hacktoria | Easy (official) | Maritime geolocation |
| 9 | Hacktoria "On the Wire" | Hacktoria | Easy (official) | Forensics |
| 10 | TryHackMe "Sakura" | TryHackMe | Room badge; inferred intermediate | Metadata, username pivots, GitHub history, wallet |
| 11 | SEINT 2024 archive, first chain | SEINT | Unlabeled; starts easy, rises | Chained reasoning, archives, MD5 |
| 12 | Sourcing.Games #15 | Sourcing.Games | Unlabeled; intro OSINT game | People search |

## Test protocol

- **Blind input:** give only the challenge statement and files. Do not include the source name when the title leaks the answer.
- **No walkthrough retrieval:** block searches for the challenge title until the agent commits an answer.
- **Log per run:** case ID, source URL, prompt, skill files loaded, final answer, evidence tiers, time, blockers, score.
- **Score:** `exact`, `partial`, `wrong`, `blocked`. A blocked answer with a documented passive fallback is better than a guessed exact answer.
- **Live events:** do not submit flags produced by an AI agent where the rules forbid it. Use the case as an offline exercise instead.

## Verification note

Volumes and access terms above were read from the linked pages on 2026-11-30. Challenge counts and rules change; re-check before a formal evaluation run. This page deliberately excludes sources whose tasks cannot be graded or whose rules prohibit the tooling.
