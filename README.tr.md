<div align="center">

[English](README.md) · **Türkçe**

# Kupel

### AI Ajanları İçin Odaktan Bağımsız OSINT Araştırma Skill'i

**Ajanınıza canlı doğrulanmış açık kaynak API'ları, opsiyonel yerel OSINT CLI reçeteleri ve kanıt temelli bir soruşturma omurgası kazandırın — zorunlu kurulum olmadan.**

[![Sürüm](https://img.shields.io/badge/s%C3%BCr%C3%BCm-v0.9.2-2563EB?style=flat-square)](.agents/skills/osint/SKILL.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Antigravity_%7C_Claude_%7C_Codex_%7C_Cursor-111827?style=flat-square)](.agents/skills/osint/SKILL.md)
[![Zorunlu Bağımlılık Yok](https://img.shields.io/badge/ba%C4%9F%C4%B1ml%C4%B1l%C4%B1k-s%C4%B1f%C4%B1r_zorunlu-16A34A?style=flat-square)](docs/LOCAL-TOOLS.md)
[![Canlı Testler](https://img.shields.io/badge/canl%C4%B1_ajan_testi-14%2F14_ba%C5%9Far%C4%B1l%C4%B1-0EA5E9?style=flat-square)](docs/VALIDATION.md)

[Hızlı Başlangıç](#hızlı-başlangıç) · [Nasıl Çalışır?](#nasıl-çalışır) · [Modüller ve Yetenekler](#modüller-ve-yetenekler) · [Opsiyonel Yerel Araçlar](#opsiyonel-yerel-araçlar-bring-your-own-tools) · [Canlı Doğrulama](#canlı-doğrulama-özeti) · [Yol Haritası](#yol-haritası) · [Dokümantasyon](#dokümantasyon)

</div>

---

## Neden Kupel?

Çoğu OSINT prompt veya rehber seti iki uçtan birine savrulur: ya yarısı ölmüş dev bir yer imi listesine dönüşür ya da modeli gereksiz kurallarla kilitleyip halüsinasyon, isim çakışması veya Cloudflare CDN IP'sini gerçek sunucu sanma gibi hatalara açık bırakır.

Kavramsal omurgasını [REA (`morluto/rea`)](https://github.com/morluto/rea) projesinin modüler ve kanıt odaklı disiplininden alıp OSINT'in gerçekliğine uyarlayan **Kupel**, AI'ı kısıtlayan bir kelepçe değil **yetenek ve kaynak çarpanı** olarak tasarlanmıştır:

- **Canlı Doğrulanmış Açık Kaynak & API Katalogları:** Her alan modülünde canlı test edilmiş ücretsiz/açık API uç noktaları, protokol sorguları, veri setleri ve arama şablonları (§7 Toolbox) bulunur; ajan tahmin etmek yerine doğrudan birincil kaynağa gider.
- **Opsiyonel Yerel Araç Katmanı (Bring-Your-Own-Tools):** Sıfır kurulumla doğrudan web/API üzerinden çalışır; makinede `exiftool`, `ffmpeg`, `yt-dlp`, `subfinder`, `maigret`, `gau` gibi hazır CLI araçları kuruluysa tek komutluk tarayıcı (`check_tools.py`) ile bunları otomatik kullanır.
- **Kanıt Öncelikli Epistemik Omurga:** **Gözlem (`Observed`)**, **Türetme (`Derived`)**, **Çıkarım (`Inferred`)** ve **Bilinmez (`Unknown`)** katmanlarını `[E#]` etiketleri, UTC zaman damgası ve 5 seviyeli kaynak otoritesi (`A1`–`A5`) ile ayırır; döngüsel habercilik ve AI arama özeti halüsinasyonlarını yakalar.
- **Gerçek OSINT Engellerine Hazır:** *Kapsam ≠ Yokluk*, 5 kararlı **Entity Resolution** (isim/handle çakışması ve çok-kiracılı CDN/PaaS ayıklama) ve login duvarı / `403` / CAPTCHA / `502` durumları için **Erişim Engeli Yedek Merdiveni (Fallback Ladder)** içerir.
- **Aşamalı Yükleme (Progressive Disclosure):** Kompakt `SKILL.md` (`162` satır), yalnızca eldeki girdinin gerektirdiği `references/*.md` modüllerini bağlama yükler.

---

## Nasıl Çalışır?

```mermaid
flowchart LR
    A["Ham Girdi (Seed)<br/>Domain / Handle / Fotoğraf / Kurum / URL"] --> B["İlk Temas Triyajı &<br/>Araç Keşfi (check_tools.py)"]
    B --> C["İlgili Modülleri Yükle<br/>Aşamalı Yükleme"]
    C --> D["Doğrulanmış Açık API'lar &<br/>Kurulu Yerel CLI'larla Topla"]
    D --> E{"Engel / Belirsizlik /<br/>Çakışma Var mı?"}
    E -- "Evet" --> F["Fallback Merdiveni &<br/>Entity Resolution"]
    F --> D
    E -- "Hayır" --> G["Kanıtlı Rapor<br/>[E#] + Otorite + Bilinmezler Defteri"]
```

---

## Hızlı Başlangıç

### 1. Repoyu Klonlayın

Kupel standart `.agents/skills/<name>/SKILL.md` yapısını kullanır; **Antigravity**, **Claude Code**, **Codex**, **Cursor** ve `skills.sh` uyumlu ajanlar tarafından otomatik keşfedilir:

```bash
git clone https://github.com/Leucosiann/Kupel.git
cd Kupel
```

### 2. Kurulu Opsiyonel Araçları Kontrol Edin (Salt Okunur)

```bash
python .agents/skills/osint/scripts/check_tools.py
```

### 3. Örnek İstemler

- **Teknik Altyapı:** *"`example.org` alan adının kamuya açık altyapısını, barındırma/CDN mimarisini, sertifika ayak izini, yasal işletmecisini ve web arşivi geçmişini haritala."*
- **Kimlik & Eşleştirme:** *"`X` kullanıcı adının, `X.org` alan adının ve açık platformlardaki `X` profillerinin aynı varlığa ait olup olmadığını çakışma ve login duvarlarını gözeterek doğrula."*
- **Görsel Konum & Zaman:** *"`foto.png` görselini incele: en az 3 bağımsız nirengi noktasıyla konumunu doğrula, çekim yılını sınırla ve görünen tabela/linkleri teyit et."*
- **Kurumsal & Sicil İncelemesi:** *"`X` vakfı/kurumu ile ticari iştiraklerini ayıran yasal varlıkları, sicil numaralarını, sahiplik/yönetişim bağlarını ve alan adı sınırlarını çıkar."*
- **Web Arşivi Adli Analizi:** *"`example.org` için sahiplik sürekliliğini arşiv geçmişiyle test et, büyük platform geçişlerini tarihle ve silinmiş eski URL içeriklerini ham `id_` replay ile kurtar."*

---

## Modüller ve Yetenekler

| Modül | Odak / Arketip | Öne Çıkan Doğrulanmış Kaynaklar, API'lar ve Yetenekler |
| :--- | :--- | :--- |
| **[`infrastructure.md`](.agents/skills/osint/references/infrastructure.md)** | Yapısal / Teknik | DoH DNS (`A`..`CAA`/`DS`/`_atproto`), thin→registrar RDAP, `crt.sh` & CertSpotter CT, **Shodan InternetDB**, **URLScan**, HackerTarget, RIPEstat, PeeringDB, npm/PyPI/Crates/Docker Hub, CDN/PaaS ayrımı |
| **[`selectors-and-people.md`](.agents/skills/osint/references/selectors-and-people.md)** | Belirsiz / Kimlik | Entropi & çakışma savunması, GitHub API + `.patch` commit e-postası, **Keybase** & OpenPGP HKP, Bluesky/Mastodon/WebFinger, HN Algolia, Stack Exchange, Gravatar, ORCID/OpenAlex, **WhatsMyName** JSON, WordPress API, soft vs. hard authwall |
| **[`media-and-location.md`](.agents/skills/osint/references/media-and-location.md)** | Görsel / Bağlamsal | SHA-256 & EXIF/PDF/video metaverisi, görsel ayrıştırma, ≥3 nirengili konum hunisi, **Overpass QL**, Photon/OpenTopoMap, **Esri World Imagery Wayback**, **AWS 30 m DEM** (3B ufuk çizgisi), Wikimedia GeoSearch, **Open-Meteo Geçmiş Hava Durumu**, güneş geometrisi |
| **[`organizations.md`](.agents/skills/osint/references/organizations.md)** | Kurumlar & Vakıflar | **GLEIF LEI** + Level 2 konsolidasyon ağaçları, **SEC EDGAR** REST/EFTS, IRS EO BMF & TEOS XML (`Range`), ProPublica, UK Companies House & Charity Commission, **EU VIES VAT**, **LittleSis**, **USASpending (`POST`)**, borsaya kote PSC muafiyeti & TR-1/13D, taranmış PDF fallback'i |
| **[`archives-historical.md`](.agents/skills/osint/references/archives-historical.md)** | Web Arşivleri & Tarihçe | Wayback CDX (`collapse=digest`, `warc/revisit` filtresi), gzip-güvenli ham `id_` replay + `X-Archive-Orig-*` başlıkları, Availability API, **Common Crawl** Index & WARC byte-range, URLScan DOM geçmişi, süreklilik testi |
| **[`breaches-and-exposure.md`](.agents/skills/osint/references/breaches-and-exposure.md)** | Sızıntı & Maruziyet | **HIBP** ihlal kataloğu, **XposedOrNot**, **Shodan InternetDB**, **URLScan**, **CISA KEV**, **MITRE CVE**, **OSV.dev**, **Ransomware.live** (`A5` doğrulama), backport/unloaded-module CVE & API-scrape savunması |
| **[`financial-crypto.md`](.agents/skills/osint/references/financial-crypto.md)** | Blokzincir & Açık Finans | Anahtarsız **Mempool.space** (BTC), **Blockscout v2** (ETH/L2) + **açık L2 JSON-RPC** yedekleri, **DeFiLlama**, **OpenCollective** GraphQL, ileri/ters ENS, omnibus/mikser/homoglyph-poisoning tuzakları |
| **[`academic-legal-patents.md`](.agents/skills/osint/references/academic-legal-patents.md)** | Akademi, Patent & Hukuk | **OpenAlex**, **CrossRef**, **ORCID**, **ROR v2**, **arXiv**, **PubMed** / **Europe PMC**, **DataCite**, **NSF** / **CORDIS** / **ClinicalTrials v2**, **Google Patents**, **UK Case Law**, **HUDOC AİHM**, **EU Cellar SPARQL**, **Federal Register** |
| **[`transport-telemetry.md`](.agents/skills/osint/references/transport-telemetry.md)** | Havacılık & Denizcilik | Açık **adsb.lol** & **adsb.fi** (`mil`/`ladd`/`pia`), **OpenSky**, **hexdb**, **OurAirports**, Finlandiya **Digitraffic AIS (`A1`)**, **VesselFinder**, **UN/LOCODE**, IMO/MMSI/ICAO24 doğrulama, trustee/SPV & spoofing savunması |
| **[`multilingual-search.md`](.agents/skills/osint/references/multilingual-search.md)** | Çok Dilli OSINT | 7 dilde ticari ve dernek/vakıf yerel sicil terimleri (TR/DE/FR/NL/ES/RU/AR), diyakritik/transliterasyon varyantları, Wikidata & GLEIF kod çözümleyicileri, bölgesel motorlar (Yandex, Naver, Baidu, Seznam) |
| **[`local-tools.md`](.agents/skills/osint/references/local-tools.md)** | Yerel CLI Reçeteleri | **28 CLI aracı** ve **4 Python kütüphanesi** için etkileşimsiz JSON/sessiz çalıştırma komutları (`local-only` / `passive` / `target-touching`) ve API yedekleri |
| **[`epistemics-and-verification.md`](.agents/skills/osint/references/epistemics-and-verification.md)** | Çekirdek Omurga | 4 epistemik durum, `A1`–`A5` otorite skalası, AI özeti halüsinasyon kuralı, 5 kararlı Entity Resolution, çelişki çözümü, 7 engelli Fallback Merdiveni |
| **[`pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md)** | Çapraz Akışlar | Modüller arası pivot matrisi + 5 odaksız rehber akış (`triage-seed`, `map-entity-footprint`, `resolve-identity`, `verify-media-or-claim`, `compare-over-time`) |

---

## Opsiyonel Yerel Araçlar (Bring-Your-Own-Tools)

Kupel hiçbir yazılımı izinsiz kurmaz ve araçlar eksik olduğunda çalışmayı durdurmaz. Toplu subdomain taraması, video/EXIF adli incelemesi veya taranmış PDF OCR için en yüksek getirili **Tier 1** araçlarla başlayabilirsiniz (28 aracın tamamı için Windows/macOS/Linux kurulum komutları: [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md)):

| Tier 1 Aracı | Görevi | Mod |
| :--- | :--- | :--- |
| **`exiftool`** | Fotoğraf/video/PDF/Office için derin metadata JSON çıkarımı | Yerel |
| **`ffmpeg` / `ffprobe`** | Videodan kare çıkarma ve akış/kapsayıcı metaverisi JSON | Yerel |
| **`yt-dlp`** | Videoyu indirmeden zengin platform metaverisi JSON çekme | Pasif |
| **`subfinder`** | Çok kaynaklı hızlı pasif subdomain keşfi | Pasif |
| **`maigret`** | Yüzlerce sitede kullanıcı adı taraması ve JSON profil dökümü | Pasif |

---

## Canlı Doğrulama Özeti

Kâğıt üstü senaryolar yerine **14 bağımsız canlı ajan testi** (10 alan değerlendirmesi + 4 kör Hard dış benchmark ve **75+ açık API uç noktasının canlı erişim kontrolü**) çalıştırılmış, yakalanan tüm gerçek sürtünmeler skill'e geri işlenmiştir:

| # | Test Edilen Alan | Kamuya Açık Hedef | Öne Çıkan Doğrulanmış Sonuç |
| :-: | :--- | :--- | :--- |
| 1 | Altyapı (`infrastructure.md`) | `bellingcat.com` | 2006'daki ilgisiz eski sahibi (`Cliff One`) ayırdı, Cloudflare proxy'sini ve `crt.sh` gecikmesini yakaladı, `A2 ↔ A2` GitHub bağını ve UK dormant şirketi doğruladı |
| 2 | Kimlik & Eşleştirme (`selectors-and-people.md`) | `gralhix` / `Sofia Santos` | **2 AI arama özeti halüsinasyonunu yakaladı** (`@Gralhix` X inaktif; boş `github.com/Gralhix` birleştirilmedi), 20 Automattic SAN'ını eledi, UK avukat isim çakışmasını ayırdı |
| 3 | Kör Görsel Konum (`media-and-location.md`) | Ham fotoğraf *(çözüm araması yasak)* | 5 nirengi noktasıyla Lizbon Vasco da Gama girişini (`~38.7677° N, 9.0961° W`), `2019` yılını ve bulanık posterdeki `www.tutankamon.pt` linkini kör olarak buldu |
| 4 | Modül Dışı Omurga *(`organizations.md` öncesi)* | `Signal Technology Foundation` | ProPublica 1 yıllık API gecikmesini aşıp doğrudan `A1` TY2025 IRS Form 990 XML'ini çekti; tek üyeli kontrolü ve `A2 ↔ A2` vs. teknik `A1` ayrımını netleştirdi |
| 5 | ABD Dışı Kurumsal (`organizations.md`) | `Raspberry Pi` Vakfı & `Holdings plc` | 5 GLEIF LEI'yi (Guernsey EBT & süresi dolmuş MidCo dahil) ve halka arz sonrası tam hisse oranını (`%41,28` / `%44,27`) çıkardı; bilanço çelişkisini ve 3 günlük RNS gecikmesini yakaladı |
| 6 | 25 Yıllık Web Arşivi (`archives-historical.md`) | `owasp.org` & eski wiki yolları | 25 yıllık kesintisiz sahipliği (`2001`–`2026`), Ocak 2020 66 saatlik MediaWiki→GitHub Pages geçişini ve Eylül 2026 Vercel/Next.js göçünü 4 kaynakla doğruladı |
| 7 | Sızıntı & Maruziyet (`breaches-and-exposure.md`) | `dropbox.com` / `trello.com`, `scanme.nmap.org`, `CVE-2021-44228`, `Brit Ltd` | Aynı HIBP `IsVerified: true` bayrağına rağmen Dropbox sunucu ihlali ile Trello API kazımasını ayırdı, InternetDB backport/unloaded-module CVE'lerini `Inferred` işaretledi, KEV+OSV doğruladı ve `incransom` iddiasını `A5 — Unverified` tuttu |
| 8 | Kripto & Çok Dilli (`financial-crypto.md` + `multilingual-search.md`) | `torproject.org` BTC/ETH, `webpack`, `wikimedia.de` | Tor BTC/ETH doğruladı + Optimism'de `0.675 ETH` yakaladı, `50/50` Unicode-homoglyph ERC-20 address-poisoning sahteciliğini ve `torproject.eth` squatter'ını çürüttü, `webpack`/OSC/OpenJS sınırını ve Alman `e. V.` yönetişimini (`VR 23855 B`, `§ 26 BGB`) 6 çeviri/GLEIF kaymasıyla birlikte çıkardı |
| 9 | Akademi, Patent & Hukuk (`academic-legal-patents.md`) | CRISPR `10.1126/science.1225829`, `US8697359B1` vs `US20140068797A1`, AİHM *Big Brother Watch*, GDPR, UK DPA 2018 | İsimdaş Charpentier ORCID'sini (`0000-0001-8534-8388`) eledi, Google Patents `A4` assignee bozulmasını (`"UC San Diego"`) `A1` USPTO PDF'leriyle yakaladı, AİHM `001-210077` + EU Cellar GDPR + UK DPA 2018 + `A1` CAFC temyiz PDF'lerini (`17-1907`, `22-1653`) doğruladı |
| 10 | Havacılık & Denizcilik (`transport-telemetry.md`) | `N628TS` / `a835af`, canlı 25 nm `LTFM`, `IMO 9811000` (*Ever Given*), Fintraffic `Digitraffic` AIS | 3 ADS-B kaynağında `17` kesişen canlı `LTFM` uçağını doğruladı, `hexdb` bayat isim/rota ve OurAirports `1.66 km` ARP sapmasını yakaladı, *Ever Given* Panama→Liberya bayrak değişimini Wayback `id_` ile kanıtladı ve `FINLANDIA` 20-bit AIS ETA + çift yönlü `"EEVAN<>FIHEL"` tuzağını çözdü |
| 11–14 | Kör Hard Benchmark'lar (`media` + `archives` + `multilingual` + yerel CLI'lar) | Kör Gralhix **#019** (transkript), **#022** (JP liman CCTV), **#029** (UK tren yansıması), **#030** (2007 DRC video) | **4/4 kör benchmark başarısı:** salt metinden `Moskee Okba Ibn Nafi` (`Gent`, ~13 m); Yamoto Limanı MOBOTIX (`202.239.224.34`, `38.40946, 141.24457`), mavi plaka `56-36` ve `31-20` için Facebook login sınırına uyum; 3B çift-yansıma ışın izlemesiyle *The Fair Botanists* + **LNER Azuma Coach H, Seat 83**; `ffmpeg` ses + **Esri Wayback 2008 WV01** + **3B DEM** ile Bulengo 2007 çadırı (`-1.62372, 29.12710`) |

Tüm test detayları ve `v0.1.0 → v0.9.2` düzeltmeleri [docs/VALIDATION.md](docs/VALIDATION.md) dosyasındadır.

---

## Depo Yapısı

```text
.
├── README.md                                        # Proje özeti (İngilizce)
├── README.tr.md                                     # Proje özeti ve rehber (Türkçe)
├── docs/
│   ├── ARCHITECTURE.md                              # Mimari kayıt, REA karşılaştırması & geçiş yolu
│   ├── LOCAL-TOOLS.md                               # Opsiyonel yerel araçlar kurulum rehberi (Tier 1–3)
│   ├── REVIEW.md                                    # Hedef vs. gerçekleşme denetimi
│   ├── TODO.md                                      # Kaynak ve yetenek odaklı yol haritası
│   └── VALIDATION.md                                # Canlı ajan değerlendirme kayıtları
├── scripts/
│   └── validate_skill.py                            # Otomatik link, anchor & frontmatter doğrulayıcısı
└── .agents/
    └── skills/
        └── osint/
            ├── SKILL.md                             # Kompakt giriş noktası (162 satır)
            ├── scripts/
            │   └── check_tools.py                   # Sıfır bağımlılıklı CLI & Python tarayıcısı
            ├── references/                          # 13 isteğe bağlı modül (9 alan + 4 çapraz omurga)
            └── resources/                           # Yeni modül şablonu & kompakt rapor şablonu
```

---

## Yol Haritası

Sıradaki planlı genişlemeler ([docs/TODO.md](docs/TODO.md)):

- **Aşama 4 — Tak-Çıkar Bölge Paketleri:** Hibrit (dork + tarayıcı + global ayna) ülke kaynak paketleri (`references/regions/tr.md`, `eu.md`, `us.md`).
- **Aşama 5 — Hızlandırıcı Yardımcı Betikler & Çoklu Model Testleri:** Tekrarlayan pasif sorgular için hafif Python yardımcıları (`wayback_fetch.py`, `domain_triage.py`, `media_meta.py`) ve farklı model boyutlarında testler.

---

## Yeni Aile Ekleme ve Doğrulama

1. [`.agents/skills/osint/resources/module-template.md`](.agents/skills/osint/resources/module-template.md) şablonunu `.agents/skills/osint/references/<aile>.md` olarak kopyalayın (canlı test edilmiş §7 Toolbox ile birlikte).
2. [`.agents/skills/osint/SKILL.md`](.agents/skills/osint/SKILL.md) yönlendirme tablosuna bir satır ekleyip frontmatter `description` alanını güncelleyin.
3. [`.agents/skills/osint/references/pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md) pivot matrisine çapraz bağlantıları ekleyin.
4. Commit öncesi tüm linkleri, `#başlık` anchor'larını ve frontmatter'ı doğrulayın:

```bash
python scripts/validate_skill.py
```

---

## Dokümantasyon

- [Mimari ve Tasarım Kaydı (ARCHITECTURE.md)](docs/ARCHITECTURE.md)
- [Opsiyonel Yerel Araçlar Rehberi (LOCAL-TOOLS.md)](docs/LOCAL-TOOLS.md)
- [Canlı Doğrulama Raporu (VALIDATION.md)](docs/VALIDATION.md)
- [Proje Değerlendirmesi ve Eksik Analizi (REVIEW.md)](docs/REVIEW.md)
- [Kaynak ve Yetenek Odaklı Yapılacaklar Listesi (TODO.md)](docs/TODO.md)
- [English README](README.md)
