# OSINT Skill Yol Haritası ve Yapılacaklar Listesi (TODO)

> **Temel Tasarım İlkesi (Kısıtlama Değil, Yetenek ve Kaynak Çarpanı):**
> Bu projenin amacı LLM'in önüne bürokratik yasaklar, yapay adım sınırları veya katı güvenlik vaazları koymak **değildir**. Amaç, LLM'e **hangi açık kaynakların, ücretsiz/anahtarsız API uç noktalarının, protokol sorgularının, arama operatörlerinin ve CLI araçlarının var olduğunu** net şekilde verip, elindeki tüm imkanları en yüksek doğrulukla kullanabilmesini sağlamaktır. Epistemik kurallar (`Observed / Derived / Inferred / Unknown`) birer kısıtlama değil, yanlış pozitifleri eleyen kalite araçları olarak kalmalıdır.

---

## Aşama 1 — Çekirdekteki Gereksiz Kısıtları Esnetme ve Teknik Hijyen *(Tamamlandı — `v0.5.0`)*

- [x] **1.1. `SKILL.md` içerisindeki kısıtlayıcı tonu "Yetenek & Araç Keşfi" yaklaşımına çevir** (`03c3791`)
  - **Ne yapıldı:** Savunmacı yasak dili ve sabit *"default: 2 hops"* tavanı kaldırılıp **Tool Discovery & Operating Principles** bölümü eklendi; ortamda kurulu CLI/Python/tarayıcı araçlarını ve açık API'ları doğrudan kullanma yönlendirmesi konuldu.

- [x] **1.2. Küçük iç doküman senkronunu kapat ve `scripts/validate_skill.py` ekle** (`03c3791`)
  - **Ne yapıldı:** `Confirmed Related Entities` kararı `selectors-and-people.md`, `pivot-and-workflows.md` ve `report-template.md` dosyalarında eşitlendi; kalıcı [validate_skill.py](../scripts/validate_skill.py) betiği eklendi.

---

## Aşama 2 — Mevcut 5 Modülü "Doğrudan Kullanılabilir Kaynak, API ve Araç Kataloğu" ile Güçlendirme *(Tamamlandı — `v0.6.0`)*

Tüm 5 modüle **canlı test edilerek doğrulanmış** (ölü `bgpview.io` ve `timetravel.mementoweb.org` elenerek, `401`/`POST`/`User-Agent` gereksinimleri açıkça işaretlenerek) **§7 Open Sources, APIs, and Tools Toolbox** bölümleri eklendi ve [module-template.md](../.agents/skills/osint/resources/module-template.md) buna göre güncellendi:

- [x] **2.1. `infrastructure.md`** — DoH, RDAP, `crt.sh`/CertSpotter, Shodan InternetDB, URLScan, HackerTarget/OTX, RIPEstat/PeeringDB, npm/PyPI/Crates/Docker Hub + CLI araçları (`dig`, `whois`, `openssl`, `subfinder`, `amass`, `httpx`, `whatweb`, `nuclei`).
- [x] **2.2. `selectors-and-people.md`** — GitHub API + `.patch` tekniği, GitLab, Keybase, OpenPGP/Ubuntu HKP, Bluesky/Mastodon/WebFinger, HN Algolia, Stack Exchange, Reddit, Gravatar, ORCID/OpenAlex, WhatsMyName JSON, WordPress API + dork şablonları & CLI araçları (`maigret`, `sherlock`, `holehe`, `ghunt`).
- [x] **2.3. `media-and-location.md`** — Photon/Nominatim, Overpass QL kesişim şablonu + OSM v0.6 bbox, Wikimedia GeoSearch, Open-Meteo Historical Weather API, YouTube oEmbed/thumbnail, PlonkIt/GeoTips, SunCalc + yerel CLI/Python araçları (`exiftool`, `ffprobe`, `pypdf`, `tesseract`, `zbarimg`, `yt-dlp`).
- [x] **2.4. `organizations.md`** — GLEIF LEI, SEC EDGAR REST & EFTS (`User-Agent` notuyla), IRS EO BMF/TEOS & ProPublica, UK Companies House/Charity Commission, EU VIES VAT, LittleSis API, USASpending (`POST` JSON), EU TED, OpenSanctions/CourtListener (web vs. API token ayrımı), Google Patents/WIPO/EUIPO.
- [x] **2.5. `archives-historical.md`** — Wayback CDX + Availability + tam flag seti (`id_`/`if_`/`im_`/`js_`/`cs_`), Common Crawl Index + WARC byte-range, URLScan, Archive.today/Ghostarchive/Perma.cc, Software Heritage (anonim bot-check uyarısıyla) + `curl --compressed`/WARC CLI araçları.
- [x] **2.6. Opsiyonel Yerel Araç Katmanı (Bring-Your-Own-Tools — `v0.7.0`)**
  - **Ne yapıldı:** Sıfır bağımlılıklı [check_tools.py](../.agents/skills/osint/scripts/check_tools.py) ortam hazırbulunuşluk tarayıcısı (`--json` / `--family` / `--versions`), ajana özel etkileşimsiz CLI reçeteleri ([local-tools.md](../.agents/skills/osint/references/local-tools.md)) ve Windows/macOS/Linux 3 kademeli kurulum rehberi ([LOCAL-TOOLS.md](LOCAL-TOOLS.md)) eklendi.

---

## Aşama 3 — Eksik Kategori Ailelerini "Kaynak Odaklı" Olarak İnşa Etme

- [ ] **3.1. `references/financial-crypto.md` — Blokzincir ve Açık Finans Modülü**
  - **Kapsam & Kaynaklar:** Anahtarsız çalışan blokzincir API'ları (`mempool.space/api/` & `blockstream.info/api/` — Bitcoin; `eth.blockscout.com/api/v2/` & diğer Blockscout ağları — Ethereum/L2 EVM; Solana/Tron açık RPC & explorer uç noktaları), ENS/SNS ad çözümleme, DeFiLlama API, açık etiket/yaptırım listeleri (OFAC kripto adresleri), açık kitlesel fonlama/hibe API'ları (`api.opencollective.com`, Gitcoin), UTXO vs. EVM analiz farkları ve borsa yatırma adresi / sıcak cüzdan kümeleme yanılgıları.
  - **Neden:** Kripto ve açık finansal akışlarda LLM'e API anahtarı olmadan canlı zincir üstü (on-chain) sorgu yapabilme gücü verir.

- [ ] **3.2. `references/transport-telemetry.md` — Havacılık, Denizcilik ve Hareketlilik Modülü**
  - **Kapsam & Kaynaklar:**
    - *Havacılık:* Anahtarsız açık ADS-B / uçak sicil API'ları (`api.adsb.lol/v2/`, `opensky-network.org/api/`, `hexdb.io/api/v1/`, `api.planespotters.net/pub/photos/hex/`), ICAO 24-bit hex ↔ kuyruk numarası dönüşümü, FAA / ulusal sivil havacılık sicilleri, ADS-B kapsama alanı vs. LADD gizlilik filtresi.
    - *Denizcilik:* IMO (kalıcı gövde kimliği) vs. MMSI / çağrı işareti / MID bayrak kodları, ITU MARS gemi veritabanı, Equasis, **Digitraffic Açık AIS API** (`meri.digitraffic.fi/api/ais/v1/` — tamamen açık canlı/geçmiş AIS!), liman ve boğaz geçiş kaynakları.
  - **Neden:** LLM'in uçak ve gemi kuyruk/IMO numaralarından doğrudan canlı ve tarihsel telemetri/fotoğraf/sicil çekebilmesini sağlar.

- [ ] **3.3. `references/breaches-and-exposure.md` — Sızıntı Metaverisi ve Siber Maruziyet Modülü**
  - **Kapsam & Kaynaklar:** HaveIBeenPwned açık sızıntı kataloğu API (`haveibeenpwned.com/api/v3/breaches`), XposedOrNot API, Shodan InternetDB, URLScan, CISA KEV JSON kataloğu, OSV.dev (`api.osv.dev`) & NVD CVE API, Ransomlook / Ransomware.live açık API'ları, açık paste/kod/konfigürasyon izi arama kalıpları.
  - **Neden:** Siber güvenlik ve tehdit istihbaratı (CTI) araştırmalarında LLM'e doğrudan sorgulanabilir zafiyet, maruziyet ve ihlal kaynaklarını sunar.

- [ ] **3.4. `references/academic-legal-patents.md` — Akademik Ağlar, Patentler ve Mahkeme Kayıtları Modülü**
  - **Kapsam & Kaynaklar:** OpenAlex API (`api.openalex.org` — yazar, kurum, makale, hibe ağı), CrossRef API, Semantic Scholar API, arXiv API, ORCID, PubMed (`eutils.ncbi.nlm.nih.gov`), Google Patents / Espacenet / Lens, CourtListener REST API, EUR-Lex / HUDOC / ulusal açık içtihat ve resmi gazete kaynakları.
  - **Neden:** Şirketlerin ve araştırmacıların en derin teknik, kurumsal ve hukuki bağlantıları patent başvurularında, akademik ortak yazarlıklarda ve dava dosyalarında bulunur.

---

## Aşama 4 — Çok Dilli Arama ve Tak-Çıkar Bölgesel Kaynak Paketleri

- [ ] **4.1. Çok Dilli ve Farklı Alfabeli Arama Rehberi Ekle**
  - **Ne yapılacak:** Hedef ülkenin yerel dilinde anahtar kelime/operatör üretme, Kiril/Arapça/Çince/Yunanca/Türkçe transliterasyon varyantları ve bölgesel arama motorları/dizinleri için pratik şablon ekle.
  - **Neden:** İngilizce dışı hedeflerde birincil (`A1`/`A2`) kaynaklara erişimi katlar.

- [ ] **4.2. Modüler Bölge Paketleri (`references/regions/<kod>.md`)**
  - **Ne yapılacak:** Tek dev dosya yerine tak-çıkar ülke kaynak kartları başlat (ör. `references/regions/tr.md`: Ticaret Sicili Gazetesi, MERSİS, KAP `kap.org.tr`, EKAP, TürkPatent, Dernekler/Vakıflar sorguları, Resmî Gazete, TKGM Parsel Sorgu / yerel harita katmanları; benzer şekilde `us.md`, `eu.md`, `uk.md`).
  - **Neden:** Her ülkenin açık veri portalları farklıdır; LLM o ülkeye ait doğrudan adresleri bildiğinde deneme-yanılma kaybetmez.

---

## Aşama 5 — Hızlandırıcı Yardımcılar ve Doğrulama (İsteğe Bağlı)

- [ ] **5.1. Tekrarlayan Sorgular İçin Hafif Yardımcı Betikler (`.agents/skills/osint/scripts/`)**
  - **Ne yapılacak:** Ajanların her seferinde sıfırdan kod yazmaması için sıfır bağımlılıklı 3 küçük Python betiği: (1) `wayback_fetch.py` (CDX + gzip-safe `id_` + `X-Archive-Orig-*`), (2) `domain_triage.py` (DoH DNS + `rel="related"` RDAP + canlı TLS SAN + InternetDB), (3) `media_meta.py` (SHA-256 + PNG/JPEG/PDF metadata).
  - **Neden:** Kısıtlama getirmez; tam tersine LLM'e hazır "tek komutluk süper-araçlar" verir ve token/zaman tasarrufu sağlar.

- [ ] **5.2. Çoklu Senaryo ve Çoklu Model Canlı Testleri**
  - **Ne yapılacak:** Yeni eklenen kaynak kataloglarını gerçek açık vakalarda (kripto cüzdan/işlem izi, uçak/gemi takibi, akademik/patent pivotu, çok katmanlı açık uçlu soru) ve farklı model boyutlarında test et.
  - **Neden:** Eklenen API ve kaynakların pratikte gerçekten çalıştığını doğrular.
