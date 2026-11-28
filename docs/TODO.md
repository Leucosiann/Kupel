# OSINT Skill Yol Haritası ve Yapılacaklar Listesi (TODO)

> **Temel Tasarım İlkesi (Kısıtlama Değil, Yetenek ve Kaynak Çarpanı):**
> Bu projenin amacı LLM'in önüne bürokratik yasaklar, yapay adım sınırları veya katı güvenlik vaazları koymak **değildir**. Amaç, LLM'e **hangi açık kaynakların, ücretsiz/anahtarsız API uç noktalarının, protokol sorgularının, arama operatörlerinin ve CLI araçlarının var olduğunu** net şekilde verip, elindeki tüm imkanları en yüksek doğrulukla kullanabilmesini sağlamaktır. Epistemik kurallar (`Observed / Derived / Inferred / Unknown`) birer kısıtlama değil, yanlış pozitifleri eleyen kalite araçları olarak kalmalıdır.

---

## Aşama 1 — Çekirdekteki Gereksiz Kısıtları Esnetme ve Teknik Hijyen

- [ ] **1.1. `SKILL.md` içerisindeki kısıtlayıcı tonu "Yetenek & Araç Keşfi" yaklaşımına çevir**
  - **Ne yapılacak:** *"Passive and lawful first / Do not..."* ağırlıklı savunmacı dili ve sabit *"default: 2 hops"* gibi yapay tavanları esnet; yerine **Ortam Yetenek Keşfi (Environment & Tool Discovery)** ekle (*ortamda `python`, `curl`, `dig`, `whois`, `exiftool`, `ffprobe`, `yt-dlp`, `subfinder`, `maigret`, tarayıcı vb. hangi araçlar varsa kullan; yoksa doğrudan açık HTTP/JSON API uç noktalarına git*).
  - **Neden:** Kullanıcı derin veya aktif/yarı-pasif bir araştırma istediğinde skill LLM'in elini bağlamamalı, elindeki araç setini sonuna kadar kullanmasını sağlamalı.

- [ ] **1.2. Küçük iç doküman senkronunu kapat ve `scripts/validate_skill.py` ekle**
  - **Ne yapılacak:** `Confirmed Related Entities` kararını `selectors-and-people.md`, `pivot-and-workflows.md` ve `report-template.md` dosyalarında eşitle; kırık link / `#anchor` / YAML frontmatter denetimini kalıcı tek bir betiğe al.
  - **Neden:** LLM'i kısıtlamadan, modüller büyüdükçe doküman içi kırık referansları sıfırda tutar.

---

## Aşama 2 — Mevcut 5 Modülü "Doğrudan Kullanılabilir Kaynak, API ve Araç Kataloğu" ile Güçlendirme

Mevcut modüller metodolojiyi iyi anlatıyor ancak LLM'in doğrudan çağırabileceği **somut uç nokta, veri seti ve araç repertuarı** genişletilmeli:

- [ ] **2.1. `infrastructure.md` — Teknik ve Ağ Kaynak Envanteri Ekle**
  - **Eklenecek kaynak/araçlar:**
    - *Anahtarsız/Açık API'lar:* Shodan InternetDB (`internetdb.shodan.io/<ip>` — açık port, CPE, CVE, hostname), URLScan API (`urlscan.io/api/v1/search/`), AlienVault OTX Passive DNS (`otx.alienvault.com/api/v1/indicators/`), HackerTarget / RapidDNS, `dns.google/resolve` & Cloudflare DoH, `rdap.org`, `crt.sh` & CertSpotter API, RIPEstat (`stat.ripe.net/data/`) & BGPView, PeeringDB API.
    - *Kod & Paket Kaynakları:* `grep.app`, GitHub Search/REST API, npm (`registry.npmjs.org`), PyPI (`pypi.org/pypi/<pkg>/json`), Crates.io, Docker Hub API.
    - *CLI / Aktif-Pasif Araçlar (ortamda varsa):* `subfinder`, `amass`, `httpx`, `dig`, `whois`, `openssl s_client`, `whatweb`, `wafw00f`, `nuclei`.
  - **Neden:** LLM sadece `crt.sh` ve standart DNS ile sınırlı kalmaz; tek IP veya domain'den pasif DNS geçmişine, açık servis özetlerine ve paket ekosistemine doğrudan ulaşır.

- [ ] **2.2. `selectors-and-people.md` — Açık Profil API'ları, Veri Setleri ve CLI Araçları Ekle**
  - **Eklenecek kaynak/araçlar:**
    - *Doğrudan Sorgulanabilir Uç Noktalar:* GitHub API + `.patch` commit e-posta tekniği (`github.com/<u >/<repo>/commit/<sha>.patch`), GitLab API, Bluesky AppView API, Mastodon WebFinger (`/.well-known/webfinger?resource=acct:...`) & Lookup API, Reddit JSON (`/user/<u>/about.json`), Hacker News Algolia API (`hn.algolia.com/api/v1/users/`), Keybase API (`keybase.io/_/api/1.0/user/lookup.json`), PGP Keyservers (`keys.openpgp.org`, `keyserver.ubuntu.com`), Gravatar JSON (`gravatar.com/<sha256>.json`), Stack Exchange API, ORCID (`pub.orcid.org`) & OpenAlex (`api.openalex.org/authors`).
    - *Platform Keşif Veri Setleri & CLI Araçları:* WhatsMyName açık JSON veri seti (yüzlerce sitede kullanıcı adı URL şablonları), `maigret`, `sherlock`, `holehe`, `ghunt` (ortamda kuruluysa).
    - *Arama Motoru (Dork) Şablonları:* Platform bazlı hedefli `site:`, `inurl:`, `intitle:`, `filetype:` kalıpları.
  - **Neden:** LLM kapalı sosyal medya duvarlarına çarptığında ezbere arama yapmak yerine doğrudan JSON döndüren açık uç noktalardan yüksek kaliteli veri çeker.

- [ ] **2.3. `media-and-location.md` — Coğrafi Sorgu, Hava Durumu, Güneş Açısı ve Görsel Kaynaklar Ekle**
  - **Eklenecek kaynak/araçlar:**
    - *Coğrafi & Görsel API'lar:* Hazır **Overpass QL sorgu şablonları** (iki/üç nesneyi belirli yarıçapta kesiştirme — örn. *"köprü + demiryolu + cami/kilise 300m içinde"*), Nominatim & Photon (`photon.komoot.io`), Wikimedia Commons GeoSearch API (koordinat etrafındaki fotoğrafları listeleme), Wikidata SPARQL, Mapillary / KartaView.
    - *Kronolokasyon Kaynakları:* **Open-Meteo Historical Weather API** (`archive-api.open-meteo.com/v1/archive` — anahtarsız geçmiş saatlik bulut/yağış/sıcaklık doğrulaması), güneş azimut/yükselti hesaplama formülü/Python şablonu.
    - *Ülke/Bölge Görsel İpucu Rehberleri:* Plaka, elektrik direği, bollard, yol çizgisi, sokak tabelası ayrımı için açık referans kaynaklar (GeoTips / PlonkIt mantığı).
    - *CLI / Yerel Araçlar:* `exiftool`, `ffprobe`/`ffmpeg`, `pdfinfo`/`pypdf`, `tesseract` (OCR), `zbarimg` (QR/barkod), `yt-dlp`.
  - **Neden:** Görsel konum ve zaman doğrulamasında LLM'e doğrudan çalıştırabileceği Overpass QL, geçmiş hava durumu API'sı ve yerel medya ayrıştırma araçlarını verir.

- [ ] **2.4. `organizations.md` — Küresel Sicil, İhale, Marka/Patent ve Mahkeme API'ları Ekle**
  - **Eklenecek kaynak/araçlar:**
    - *Kurumsal & Finansal API'lar:* GLEIF LEI API (`api.gleif.org`), SEC EDGAR REST & Full-Text Search API (`data.sec.gov`, `efts.sec.gov` — özel `User-Agent` başlık gereksinimiyle birlikte!), IRS EO BMF CSV & TEOS XML indeksleri, ProPublica Nonprofit API, UK Companies House & Charity Commission, OpenCorporates, EU VIES VAT kontrolü.
    - *İlişki, Yaptırım, İhale & Mahkeme Kaynakları:* **OpenSanctions** (`opensanctions.org`), **LittleSis API** (`littlesis.org` — yönetim kurulu/bağış ağları), USASpending API, EU TED (Avrupa ihaleleri), Dünya Bankası yaptırım/proje API'ları, **CourtListener REST API** (`courtlistener.com/api/rest/v4/`), WIPO / EUIPO / Google Patents (`patents.google.com`).
  - **Neden:** Eval 4 ve Eval 5'te görüldüğü üzere LLM hangi açık toplu veri veya API'nın var olduğunu bildiğinde CAPTCHA'lı eyalet/ülke portallarının etrafından saniyeler içinde dolaşabiliyor.

- [ ] **2.5. `archives-historical.md` — Kod Arşivleri ve Çoklu Arşiv Uç Noktaları Ekle**
  - **Eklenecek kaynak/araçlar:**
    - **Software Heritage API** (`archive.softwareheritage.org/api/1/` — silinmiş GitHub/GitLab/paket repolarını ve commit geçmişini kurtarmak için anahtarsız açık API!), Wayback tam flag tablosu (`id_`, `if_`, `im_`, `js_`, `cs_`), Common Crawl CDX + WARC byte-range okuma kalıbı, Memento TimeMap (`timetravel.mementoweb.org/timemap/json/`), URLScan geçmiş DOM/ekran görüntüsü arşivi, Archive.today / Ghostarchive / Perma.cc.
  - **Neden:** Sadece silinmiş web sayfalarını değil, silinmiş açık kaynak kod depolarını ve geçmiş DOM durumlarını da kurtarma yeteneği kazandırır.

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
