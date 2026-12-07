<div align="center">

[English](README.md) · **Türkçe**

# Kupel

### AI Ajanları İçin Odak-Bağımsız OSINT Araştırma Skill'i

[![Web Sitesi](https://img.shields.io/badge/web_sitesi-kupel.wtf-18181B?style=flat-square)](https://kupel.wtf)
[![Sürüm](https://img.shields.io/badge/sürüm-v0.9.2-2563EB?style=flat-square)](.agents/skills/osint/SKILL.md)
[![npm](https://img.shields.io/npm/v/kupel?style=flat-square&label=npm&color=CB3837)](https://www.npmjs.com/package/kupel)
[![PyPI](https://img.shields.io/pypi/v/kupel?style=flat-square&label=PyPI&color=3775A9)](https://pypi.org/project/kupel/)
[![crates.io](https://img.shields.io/crates/v/kupel?style=flat-square&label=crates.io&color=DEA584)](https://crates.io/crates/kupel)
[![Canlı Değerlendirme](https://img.shields.io/badge/canlı_test-14%2F14_geçti-0EA5E9?style=flat-square)](docs/VALIDATION.md)

<br>

<a href="https://kupel.wtf">
  <img src="docs/assets/kupel-banner.jpg" alt="Gümüş ve altını cüruftan ayıran kemik külü potası, pirinç terazi ve demir maşa gravürü" width="720">
</a>

*Adını gümüş ve altını cüruftan ayıran kemik külü potasından (cupel) alır — Kupel açık kamusal kayıtları ayıklar, doğrudan gözlemleri çıkarımlardan keskin biçimde ayırır.*

<br>

[**Web Sitesi (kupel.wtf)**](https://kupel.wtf) · [Hızlı Başlangıç](#hızlı-başlangıç) · [Nasıl Çalışır](#nasıl-çalışır) · [Modüller](#modüller) · [Epistemik Omurga](#epistemik-omurga) · [Opsiyonel Yerel Araçlar](#opsiyonel-yerel-araçlar) · [Canlı Doğrulama](#canlı-doğrulama) · [Dokümantasyon](#dokümantasyon)

</div>

---

## Genel Bakış

**Kupel**, AI ajanları (**Antigravity**, **Claude Code**, **Codex**, **Cursor** ve `.agents/skills/` uyumlu diğer istemciler) için hazırlanmış yalın Markdown tabanlı bir açık kaynak istihbarat (OSINT) skill'idir. [`.agents/skills/osint/`](.agents/skills/osint/SKILL.md) altında yer alır, sıfır bağımlılıklı tek bir Python tarama betiği ile gelir; **sunucu, zorunlu paket veya ücretli API anahtarı gerektirmez**.

> **Web Sitemiz Yayında:** Etkileşimli kanıt örneklerini, alan modüllerini ve canlı test özetlerini **[kupel.wtf](https://kupel.wtf)** adresinde inceleyebilirsiniz.

Çoğu OSINT istem paketi ya güncelliğini yitirmiş bağlantı yığınlarına dönüşür ya da modeli katı yasaklarla boğarken hâlâ kullanıcı adı uydurmasına, isim çakışmalarını birleştirmesine veya bir Cloudflare CDN IP'sini kaynak sunucu sanmasına göz yumar. Kupel bir kısıtlama değil, **yetenek ve doğrulama çarpanı** olarak çalışır:

- **Önce Canlı Doğrulanmış Açık API'lar:** Her alan modülü, ücretsiz ve anahtarsız API'lar, resmî siciller, protokoller ve veri setlerinden oluşan canlı test edilmiş bir `§7 Toolbox` ile gelir; ajan arama özetlerinden tahmin yürütmek yerine doğrudan birincil kaynaklara gider.
- **Aşamalı Yükleme (Progressive Disclosure):** Kompakt `162` satırlık [`SKILL.md`](.agents/skills/osint/SKILL.md) ilk girdi incelemesini yapar ve yalnızca ilgili alan modül(ler)ini bağlama yükler.
- **Kanıt Odaklı Epistemik Omurga:** **Observed (Gözlenen)**, **Derived (Türetilen)**, **Inferred (Çıkarım)** ve **Unknown (Bilinmeyen)** ifadelerini sıralı `[E#]` etiketleri, UTC zaman damgaları ve `A1`–`A5` kaynak otorite dereceleriyle ayırır.
- **Gerçek OSINT Hata Modlarına Karşı Tasarım:** **Kapsam ≠ Yokluk**, 5 kararlı **Varlık Eşleştirme (Entity Resolution)** ve giriş duvarları, `403`/WAF engelleri, CAPTCHA veya kaynak kesintileri için pasif **Yedek Merdiveni (Fallback Ladder)** uygular.
- **Opsiyonel Yerel Araçlar (BYOT):** Hiçbir kurulum olmadan açık HTTP API'larıyla çalışır; makinenizde zaten kurulu OSINT CLI araçları varsa (`exiftool`, `ffmpeg`, `yt-dlp`, `subfinder`, `maigret` vb.) bunları otomatik algılar ve etkileşimsiz JSON komutlarıyla kullanır.

---

## Hızlı Başlangıç

### 1. Skill'i Tek Komutla Kurun

[`skills.sh`](https://skills.sh) üzerinden doğrudan mevcut çalışma alanınıza (veya `-g` ile tüm projelere global olarak) kurun:

```bash
# Proje içi kurulum (.agents/skills/osint/)
npx skills add Leucosiann/Kupel

# Global kurulum (tüm projelerde geçerli)
npx skills add Leucosiann/Kupel -g
```

<details>
<summary>Alternatif kurulum yolları (CLI / git clone)</summary>

**Manuel klonlama:**
```bash
git clone https://github.com/Leucosiann/Kupel.git
cd Kupel
```

**npm / PyPI / crates.io CLI (`kupel`) üzerinden:**
```bash
# Node.js (sıfır bağımlılık)
npx kupel init          # veya: npx kupel init -g

# Python (sıfır bağımlılık)
pip install kupel
kupel init              # veya: kupel init -g

# Rust / Cargo (sıfır bağımlılık)
cargo install kupel
kupel init              # veya: kupel init -g
```

</details>

### 2. Opsiyonel Yerel Araçları Kontrol Edin (Salt Okunur)

Makinenizde halihazırda kurulu yerel OSINT CLI'larını ve Python kütüphanelerini tek komutta tarayın (hiçbir yazılım kurmaz veya değiştirmez):

```bash
python .agents/skills/osint/scripts/check_tools.py
# veya pip/npx kuruluysa:
kupel check
```

### 3. Örnek İstemler

- **Altyapı ve Barındırma:** *"`example.org` alan adının kamuya açık altyapısını, CDN/barındırma yapısını, sertifika ayak izini ve yasal işletmecisini çıkar."*
- **Görsel Konum ve Tarih Belirleme:** *"`foto.jpg` görselini en az üç bağımsız nirengi noktasıyla konumlandır, çekim tarihini sınırla ve kalan bilinmezleri belirt."*
- **Varlık Eşleştirme:** *"`kullanici_x`, `example.org` ve bu isimdeki açık kod depolarının aynı varlığa ait olup olmadığını çakışma ve giriş duvarlarını gözeterek doğrula."*
- **Kurum ve Web Arşivi:** *"`X` kurumunun yasal tüzel yapısını, resmî sicil kayıtlarını, sahiplik bağlarını ve alan adı tarihindeki dönemler arası sürekliliğini izle."*
- **Kripto, Patent veya Telemetri:** *"`0x...` adresinin Ethereum ve L2 bakiyelerini (address-poisoning sahtelerini eleyerek) denetle ya da `N...` kuyruk numaralı uçağın açık ADS-B kayıtlarını doğrula."*

---

## Nasıl Çalışır

```mermaid
flowchart LR
    A["Ham Girdi(ler)<br/>Alan Adı / Hesap / Medya / Kurum / ID"] --> B["İlk İnceleme ve<br/>Araç Keşfi (check_tools.py)"]
    B --> C["Aşamalı Yükleme<br/>İlgili Alan Modülünü Aç"]
    C --> D["Pasif Toplama<br/>Açık API'lar ve Yerel CLI'lar"]
    D --> E{"Engel, Duvar<br/>veya Çakışma?"}
    E -- "Evet" --> F["Yedek Merdiveni ve<br/>Varlık Eşleştirme"]
    F --> D
    E -- "Hayır" --> G["Kanıtlı Rapor<br/>[E#] + A1-A5 + Bilinmeyenler"]
```

---

## Modüller

[`SKILL.md`](.agents/skills/osint/SKILL.md) (`162` satır) ilk girdi incelemesini, kanıt etiketlemeyi ve yönlendirmeyi yönetir. [`.agents/skills/osint/references/`](.agents/skills/osint/references/) altındaki modüller yalnızca ihtiyaç duyulduğunda yüklenir (tüm skill toplam `2.464` satır):

### Alan Modülleri (9)

| # | Modül | Kapsam ve Temel Açık Kaynaklar |
| :-: | :--- | :--- |
| 01 | [`infrastructure.md`](.agents/skills/osint/references/infrastructure.md) | DoH DNS, ince/kayıtçı RDAP, Certificate Transparency (`crt.sh`/CertSpotter), ASN/peering, Shodan InternetDB, URLScan, CDN vs. kaynak sunucu ayrımı |
| 02 | [`selectors-and-people.md`](.agents/skills/osint/references/selectors-and-people.md) | Kullanıcı adları, e-postalar, PGP/Keybase, GitHub/GitLab/Bluesky/Mastodon açık API'ları, isim çakışması savunması, varlık ayrıştırma |
| 03 | [`media-and-location.md`](.agents/skills/osint/references/media-and-location.md) | Görsel/video/PDF metaverisi, görsel ayrıştırma, OSM/Overpass, Esri World Imagery Wayback, AWS 30 m DEM ufuk çizgisi, Open-Meteo geçmiş hava durumu |
| 04 | [`organizations.md`](.agents/skills/osint/references/organizations.md) | Şirket ve vakıf sicilleri (GLEIF, SEC EDGAR, IRS 990 XML, UK Companies House, AB VIES), sahiplik/UBO/PSC ve DTR 5, kamu harcamaları, taranmış PDF yedekleri |
| 05 | [`archives-historical.md`](.agents/skills/osint/references/archives-historical.md) | Wayback CDX ve gzip uyumlu ham `id_` kayıtları, `X-Archive-Orig-*` başlıkları, Common Crawl WARC aralıkları, dönemler arası alan adı sürekliliği |
| 06 | [`breaches-and-exposure.md`](.agents/skills/osint/references/breaches-and-exposure.md) | İhlal katalogları (HIBP, XposedOrNot), pasif IP/web maruziyeti, CISA KEV, MITRE CVE, OSV, doğrulanmamış `A5` sızıntı iddialarının sınanması |
| 07 | [`financial-crypto.md`](.agents/skills/osint/references/financial-crypto.md) | Bitcoin (`mempool.space`) ve EVM/L2 gezginleri (Blockscout), açık L2 JSON-RPC yedekleri, ENS kontrolleri, OpenCollective GraphQL, omnibus ve address-poisoning tuzakları |
| 08 | [`academic-legal-patents.md`](.agents/skills/osint/references/academic-legal-patents.md) | OpenAlex, CrossRef, ORCID, ROR, PubMed/Europe PMC, NSF/CORDIS hibeleri, Google Patents + birincil `A1` USPTO PDF kontrolü, UK/AB Cellar/HUDOC/CAFC hukuk API'ları |
| 09 | [`transport-telemetry.md`](.agents/skills/osint/references/transport-telemetry.md) | Açık ADS-B akışları (`adsb.lol`, `adsb.fi`, OpenSky), FAA sicili ve havalimanı doğrulama, Finlandiya Digitraffic AIS, IMO/MMSI/MID sağlaması, bayrak geçmişi |

### Ortak Rehberler ve Şablonlar (6)

| Dosya | Amaç |
| :--- | :--- |
| [`epistemics-and-verification.md`](.agents/skills/osint/references/epistemics-and-verification.md) | 4 epistemik durum, `A1`–`A5` otorite dereceleri, 5 kararlı Varlık Eşleştirme ve pasif Yedek Merdiveni |
| [`pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md) | Farklı alanlar arası çok adımlı pivot ve yapılandırılmış modlar (`triage`, `map`, `resolve`, `verify`, `compare`) |
| [`multilingual-search.md`](.agents/skills/osint/references/multilingual-search.md) | 7 dilde yerel hukuk/sicil terminolojisi, alfabe/transliterasyon varyantları ve bölgesel arama kalıpları |
| [`local-tools.md`](.agents/skills/osint/references/local-tools.md) | Algılanan yerel OSINT CLI araçları için etkileşimsiz JSON/sessiz çalıştırma reçeteleri |
| [`report-template.md`](.agents/skills/osint/resources/report-template.md) | Kanıt Defteri, Varlık Matrisi ve Bilinmeyenler Listesi içeren tam rapor şablonu |
| [`module-template.md`](.agents/skills/osint/resources/module-template.md) | Yeni alan modülleri yazmak için standart şablon |

---

## Epistemik Omurga

Kupel çıktılarında her olgusal iddia **doğrudan gözlenen** ile **hesaplanan, çıkarılan veya engellenen** arasında net biçimde ayrılır:

| Epistemik Durum | Tanım |
| :--- | :--- |
| **Observed (Gözlenen)** | Birincil veya doğrudan çekilen kayıtta UTC tarihiyle görülen olgu (`[E#]`) |
| **Derived (Türetilen)** | Bir gözlemden deterministik biçimde ayrıştırılan veya hesaplanan veri (EXIF, IP→ASN, DEM ufuk izdüşümü) |
| **Inferred (Çıkarım)** | Birden fazla kaydı ilişkilendiren, mantığı ve güven dayanağı açıkça yazılmış hipotez |
| **Unknown (Bilinmeyen)** | Gözlenemeyen, giriş/ödeme duvarı arkasında kalan (`Blocked`), belirsiz veya çelişkili durum |

**Kaynak Otorite Dereceleri:** `A1` Yetkili protokol / resmî sicil · `A2` Birincil kurum/kişi yayını · `A3` Korunmuş tarihsel arşiv (Wayback vb.) · `A4` İkincil katalog / haber / toplayıcı (arama özetleri `A1`/`A2` yerine geçmez) · `A5` Doğrulanmamış / kullanıcı kaynaklı iddia.

**Temel Güvenceler:**
- **Kapsam ≠ Yokluk:** `Partial`, `Blocked` veya `Not Checked` bir kaydın var olmadığını kanıtlamaz.
- **Zayıf Örtüşmeyle Otomatik Birleştirme Yok:** Ortak kullanıcı adları, benzer isimler veya paylaşılan CDN IP'leri doğrulanana kadar aday olarak kalır.
- **Yasal Pasif Yedekleme:** Giriş duvarları, ödeme duvarları ve CAPTCHA'lar aşılmaya çalışılmaz; `Blocked` olarak kaydedilip açık alternatiflere yönelinir.

---

## Opsiyonel Yerel Araçlar

Tüm modüller **hiçbir yerel kurulum gerektirmeden** açık HTTP API'larıyla çalışır. Makinenizde kurulu OSINT araçları varsa [`check_tools.py`](.agents/skills/osint/scripts/check_tools.py) bunları tek bir salt okunur çağrıda tespit eder (Windows'ta canlı Registry `PATH` dahil; Python `httpx` çakışmasını ayıklayarak) ve [`local-tools.md`](.agents/skills/osint/references/local-tools.md) üzerinden temiz JSON bayraklarıyla ajana sunar:

- **Medya ve Belgeler:** `exiftool`, `ffmpeg`/`ffprobe`, `yt-dlp`, `tesseract`, `zbarimg`, `pypdf`, `PIL`
- **Altyapı ve Keşif:** `dig`, `whois`, `openssl`, `subfinder`, `dnsx`, `httpx` (ProjectDiscovery), `nuclei`, `gau`
- **Kimlik ve Seçiciler:** `maigret`, `sherlock`, `holehe`

Kupel kendi başına hiçbir yazılım kurmaz. İşletim sistemine göre kurulum komutları [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md) dosyasındadır.

---

## Canlı Doğrulama

Değişiklikler kâğıt üstü kontrol listeleriyle değil, sıfırdan çalıştırılan bağımsız canlı ajan koşularıyla sınanır; pratikte görülen aksaklıklar doğrudan modüllere geri işlenir. Toplam **14 / 14 canlı değerlendirmede** (**10 yapılandırılmış alan değerlendirmesi** ve **4 kör zor Gralhix egzersizi**: `#019`, `#022`, `#029`, `#030`) Kupel gerçek kamuya açık hedefler üzerinde uçtan uca doğrulandı (`v0.1.0` → `v0.9.2`):

| Test | Odak / Egzersiz | Hedef | Canlı Doğrulanan Öne Çıkanlar |
| :-: | :--- | :--- | :--- |
| **1–3** | Altyapı, Kimlik, Kör Konum | `bellingcat.com`, `gralhix`, Gralhix `#007` | `crt.sh` 7 haftalık gecikmesi ve 2 arama özeti halüsinasyonu yakalandı; Lizbon konumu kör olarak bulundu ve yıl `2019` ile sınırlandı |
| **4–6** | Kurumlar, Yabancı Sicil, Arşiv | `Signal`, `Raspberry Pi`, `owasp.org` | `A1` IRS 990 XML doğrudan HTTP Range ile çekildi; 5 GLEIF LEI ve halka arz sonrası pay oranı doğrulandı; 25 yıllık OWASP geçiş tarihi çıkarıldı |
| **7–8** | İhlaller, Kripto ve Çok Dilli | `Dropbox`/`Trello`/`CVE-2021-44228`, `Tor`/`webpack`/`Wikimedia DE` | API taraması ile sunucu ihlali ayrıldı; L2 RPC yedeğiyle dokunulmamış Optimism ETH bulundu; 50/50 homoglyph address-poisoning sahtesi elendi |
| **9–10** | Akademi/Patent/Hukuk ve Ulaşım | `CRISPR`/`AİHM`/`GDPR`, `N628TS`/`LTFM`/`Ever Given`/`Digitraffic` | Google Patents `A4` hak sahibi hatası `A1` USPTO PDF ile yakalandı; 17 canlı ADS-B uçağı çaprazlandı ve Panama→Liberya bayrak değişimi kanıtlandı |
| **11–14** | **4 Kör Zor Benchmark** | Gralhix `#019`, `#029`, `#030`, `#022` | Fotoğrafsız Belçika ses dökümü (`#019`), 3B ışın izlemeli tren koltuğu `Coach H Seat 83` (`#029`), Kongo'da 2008 Esri Wayback + 30 m DEM ufuk çizgisi (`#030`) çözüldü; Japonya liman kamerası konumlandı ve Facebook duvarındaki plaka dürüstçe `Blocked` işaretlendi (`#022`) |

Tüm değerlendirme kayıtları ve sürüm iyileştirmeleri [docs/VALIDATION.md](docs/VALIDATION.md) dosyasındadır; etkileşimli vaka kartları için [kupel.wtf](https://kupel.wtf/#assays) sayfasına bakabilirsiniz.

---

## Genişletme ve Kontrol

### Depo Yapısı

```text
Kupel/
├── .agents/skills/osint/
│   ├── SKILL.md                  # İlk inceleme, epistemik kurallar, yönlendirme (162 satır)
│   ├── references/               # 9 alan modülü + 4 ortak rehber
│   ├── resources/                # Rapor ve yeni modül şablonları
│   └── scripts/check_tools.py    # Sıfır bağımlılıklı salt okunur yerel araç tarayıcısı
├── scripts/validate_skill.py     # Frontmatter, bağlantı, başlık çapası ve satır doğrulayıcı
└── docs/                         # Mimari, canlı test raporları, yerel araçlar, yol haritası
```

### Yeni Modül Ekleme ve Doğrulama

Yeni bir alan modülü eklerken [`.agents/skills/osint/resources/module-template.md`](.agents/skills/osint/resources/module-template.md) şablonundan başlayın, [`.agents/skills/osint/SKILL.md`](.agents/skills/osint/SKILL.md) yönlendirme tablosuna ekleyin ve tüm frontmatter, bağlantı ve başlık çapalarını doğrulayın:

```bash
python scripts/validate_skill.py
```

---

## Dokümantasyon

| Belge | Açıklama |
| :--- | :--- |
| **[kupel.wtf](https://kupel.wtf)** | Resmî proje web sitesi — etkileşimli vaka örnekleri, modüller ve test özeti |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Skill mimarisi, aşamalı yükleme ve tasarım ilkeleri |
| [docs/VALIDATION.md](docs/VALIDATION.md) | 14 koşuluk canlı doğrulama raporu ve `v0.1.0`–`v0.9.2` iyileştirmeleri |
| [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md) | İşletim sistemine göre opsiyonel yerel CLI kurulum rehberi (Windows / macOS / Linux) |
| [docs/CHALLENGE-SOURCES.md](docs/CHALLENGE-SOURCES.md) | Derlenmiş harici OSINT challenge ve benchmark kaynakları |
| [docs/TODO.md](docs/TODO.md) | Yol haritası ve planlanan bölge paketleri / yardımcı betikler |
| [docs/REVIEW.md](docs/REVIEW.md) | Tasarım incelemesi ve eksik analizi notları |

---

<div align="center">

*Epistemik yapı ve aşamalı yükleme düzeni [REA (`morluto/rea`)](https://github.com/morluto/rea) projesinden uyarlanmıştır.*

</div>
