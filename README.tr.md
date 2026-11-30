# Kupel

[English](README.md)

Kupel, AI ajanları (Antigravity, Claude Code, Codex, Cursor ve `.agents/skills/` uyumlu diğer istemciler) için hazırlanmış bir açık kaynak istihbarat (OSINT) skill'idir. Sunucu, zorunlu paket veya ücretli API anahtarı gerektirmez; [`.agents/skills/osint/`](.agents/skills/osint/SKILL.md) altında yalın Markdown modülleri ve sıfır bağımlılıklı küçük bir Python aracından oluşur.

Bir alan adı, kullanıcı adı, fotoğraf, video, kripto adresi, şirket, uçak, gemi veya hukuk kaydı verildiğinde ajan yalnızca ilgili alan modülünü yükler; canlı doğrulanmış açık kaynakları (veya makinede zaten kurulu yerel OSINT araçlarını) kullanır; doğrudan gözlemleri, çıkarımları ve erişim engellerini birbirinden ayırarak raporlar.

## Kurulum

Depoyu ajanınızın gördüğü bir çalışma alanına klonlayın veya `.agents/skills/osint/` klasörünü mevcut projenize kopyalayın:

```bash
git clone https://github.com/Leucosiann/Kupel.git
cd Kupel
```

İsterseniz makinede halihazırda kurulu yerel araçları salt okunur olarak kontrol edebilirsiniz (hiçbir kurulum yapmaz):

```bash
python .agents/skills/osint/scripts/check_tools.py
```

Örnek istemler:

- *"`example.org` alan adının kamuya açık altyapısını, CDN/barındırma yapısını, sertifika ayak izini ve yasal işletmecisini çıkar."*
- *"`foto.jpg` görselini en az üç bağımsız nirengi noktasıyla konumlandır, çekim tarihini sınırla ve kalan bilinmezleri belirt."*
- *"`kullanici_x`, `example.org` ve bu isimdeki açık kod depolarının aynı varlığa ait olup olmadığını çakışma ve giriş duvarlarını gözeterek doğrula."*

## Modüller

[`SKILL.md`](.agents/skills/osint/SKILL.md) (162 satır) ilk girdi incelemesini, kanıt etiketlemeyi ve modül yönlendirmesini yönetir. [`.agents/skills/osint/references/`](.agents/skills/osint/references/) altındaki modüller yalnızca ihtiyaç duyulduğunda yüklenir:

| Modül | Kapsam |
| :--- | :--- |
| [`infrastructure.md`](.agents/skills/osint/references/infrastructure.md) | DoH DNS, RDAP, Certificate Transparency, ASN/peering, pasif port/web tarama metaverisi, CDN vs. kaynak sunucu ayrımı |
| [`selectors-and-people.md`](.agents/skills/osint/references/selectors-and-people.md) | Kullanıcı adları, e-postalar, PGP/Keybase, açık kod/sosyal API'lar, isim çakışması savunması, varlık eşleştirme |
| [`media-and-location.md`](.agents/skills/osint/references/media-and-location.md) | Görsel/video/belge metaverisi, görsel ayrıştırma, OSM/Overpass, arşiv uydu görüntüleri, 30 m DEM ufuk çizgisi, geçmiş hava durumu |
| [`organizations.md`](.agents/skills/osint/references/organizations.md) | Şirket ve vakıf sicilleri (GLEIF, SEC, IRS 990, Companies House, AB VIES), sahiplik/PSC, kamu harcamaları, taranmış PDF yedekleri |
| [`archives-historical.md`](.agents/skills/osint/references/archives-historical.md) | Wayback CDX ve ham `id_` kayıtları, `X-Archive-Orig-*` başlıkları, Common Crawl WARC aralıkları, dönemler arası süreklilik |
| [`breaches-and-exposure.md`](.agents/skills/osint/references/breaches-and-exposure.md) | İhlal katalogları (HIBP, XposedOrNot), pasif IP/web maruziyeti, CISA KEV, MITRE CVE, OSV, doğrulanmamış sızıntı iddiaları |
| [`financial-crypto.md`](.agents/skills/osint/references/financial-crypto.md) | Bitcoin ve EVM/L2 gezginleri, açık L2 JSON-RPC yedekleri, ters ENS kontrolü, OpenCollective defterleri, omnibus ve address-poisoning tuzakları |
| [`academic-legal-patents.md`](.agents/skills/osint/references/academic-legal-patents.md) | OpenAlex, CrossRef, ORCID, ROR, PubMed/Europe PMC, NSF/CORDIS hibeleri, Google Patents + birincil PDF kontrolü, UK/AB/AİHM/ABD açık hukuk API'ları |
| [`transport-telemetry.md`](.agents/skills/osint/references/transport-telemetry.md) | Açık ADS-B akışları (`adsb.lol`, `adsb.fi`, OpenSky), uçak/havalimanı doğrulama, Finlandiya Digitraffic AIS, IMO/MMSI/MID sağlaması, bayrak geçmişi |

Bu dokuz alan modülünü dört ortak rehber destekler: [`epistemics-and-verification.md`](.agents/skills/osint/references/epistemics-and-verification.md) (`A1`–`A5` otorite dereceleri, varlık eşleştirme kararları, erişim engeli yedekleri), [`pivot-and-workflows.md`](.agents/skills/osint/references/pivot-and-workflows.md), [`multilingual-search.md`](.agents/skills/osint/references/multilingual-search.md) ve [`local-tools.md`](.agents/skills/osint/references/local-tools.md).

## Opsiyonel Yerel Araçlar

Tüm modüller ek kurulum gerektirmeden açık HTTP API'ları üzerinden çalışır. Makinenizde `exiftool`, `ffmpeg`/`ffprobe`, `yt-dlp`, `subfinder` veya `maigret` gibi araçlar kuruluysa `check_tools.py` bunları otomatik tanır (Windows'ta canlı Registry `PATH` dahil) ve ajana etkileşimsiz JSON komutlarını verir. Kupel hiçbir yazılımı kendiliğinden kurmaz.

İşletim sistemine göre kurulum komutları [docs/LOCAL-TOOLS.md](docs/LOCAL-TOOLS.md) dosyasındadır.

## Doğrulama

Değişiklikler kâğıt üstü kontroller yerine bağımsız canlı ajan koşularıyla sınanır; pratikte çıkan aksaklıklar modüllere geri işlenir. Toplam **14 canlı değerlendirmede** (10 alan değerlendirmesi ve 4 kör Gralhix egzersizi: `#019`, `#022`, `#029`, `#030`) gerçek kamuya açık hedefler üzerinde test edildi; canlı sitelerin `403` verdiği, arama özetlerinin halüsinasyon ürettiği, ikincil katalogların veri bozduğu veya hedefin giriş duvarı arkasında kaldığı durumlar (tahmin yürütülmeden engelli işaretlenerek) doğrulandı.

Tüm değerlendirme kayıtları ve sürüm düzeltmeleri (`v0.1.0` → `v0.9.2`) [docs/VALIDATION.md](docs/VALIDATION.md) dosyasındadır.

## Genişletme ve Kontrol

Yeni bir alan modülü eklerken [`.agents/skills/osint/resources/module-template.md`](.agents/skills/osint/resources/module-template.md) şablonundan başlayın, [`.agents/skills/osint/SKILL.md`](.agents/skills/osint/SKILL.md) yönlendirme tablosuna ekleyin ve tüm bağlantılarla başlık çapalarını doğrulayın:

```bash
python scripts/validate_skill.py
```

## Dokümantasyon

- [Mimari ve tasarım notları](docs/ARCHITECTURE.md)
- [Canlı doğrulama raporu](docs/VALIDATION.md)
- [Opsiyonel yerel araçlar rehberi](docs/LOCAL-TOOLS.md)
- [Yol haritası / TODO](docs/TODO.md)
- [İnceleme ve eksik analizi](docs/REVIEW.md)

*Epistemik yapı ve aşamalı yükleme düzeni [REA (`morluto/rea`)](https://github.com/morluto/rea) projesinden uyarlanmıştır.*
