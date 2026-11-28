# OSINT Araştırma Skill'i

AI agent'lar için tasarlanmış, **odaktan bağımsız (focus-agnostic) saf skill** tabanlı Açık Kaynak İstihbaratı (OSINT) araştırma iskeleti. Kavramsal omurgasını [REA (`morluto/rea`)](https://github.com/morluto/rea) projesinin kanıt ve modülerlik disiplininden alır; ağır CLI/MCP yazılım katmanı eklemeden önce **saf skill olarak gerçek vakalarda çalışan temiz bir çekirdek** kurmayı hedefler.

## Neden Klasik OSINT Listelerinden Farklı?

- **İlk Temas Triyajı (First-Contact Triage):** Masaya konulan ham ipucunu (domain, kullanıcı adı, ekran görüntüsü, fotoğraf, kurum adı) körlemesine aramaya atlamadan önce gözlemlenebilir parçalara ayırır ve doğru modüllere yönlendirir.
- **4'lü Epistemik Ayrım:** **Gözlem (`Observed`)**, **Türetme (`Derived`)**, **Çıkarım (`Inferred`)** ve **Bilinmez (`Unknown`)** katmanlarını kesin biçimde ayırır; her bulgu `[E#]` etiketi ve UTC zaman damgasıyla izlenir.
- **5 Seviyeli Kaynak Otoritesi (`A1`–`A5`):** Resmi protokol/sicilleri (`A1`), birincil yayınları (`A2`), arşivleri (`A3`), ikincil derleyici/aynaları (`A4`) ve doğrulanmamış paylaşımları (`A5`) birbirinden ayırır; döngüsel habercilik (*citogenesis*) ve AI arama özeti halüsinasyonlarına karşı koruma içerir.
- **Kapsam ≠ Yokluk:** `Partial`, `Blocked` veya `Not Checked` kapsam hiçbir zaman yokluk kanıtı sayılmaz.
- **Katı Kimlik Eşleştirme (Entity Resolution):** İsim/kullanıcı adı çakışmalarını, tek yönlü taklit hesapları ve çok-kiracılı CDN/PaaS sertifikalarını kesin bağlarla karıştırmaz.
- **Erişim Engeli Yedek Merdiveni (Fallback Ladder):** Login duvarı, paywall, WAF veya CAPTCHA asla aşılmaya çalışılmaz; engel `Blocked` olarak kaydedilir ve yasal/pasif alternatif pivotlara geçilir.
- **Aşamalı Yükleme (Progressive Disclosure):** Kısa ana `SKILL.md` (<150 satır) sadece gereken `references/*.md` dosyasını okutur.

## Dizin Yapısı

```text
.agents/skills/osint/
├── SKILL.md                                # Giriş noktası: araç keşfi, triyaj, döngü, yönlendirme
├── scripts/
│   └── check_tools.py                      # Sıfır bağımlılıklı yerel CLI & Python hazırbulunuşluk tarayıcısı
├── references/
│   ├── epistemics-and-verification.md      # Epistemoloji, otorite, entity resolution, fallback
│   ├── pivot-and-workflows.md              # Çapraz pivot matrisi + 5 odaksız workflow
│   ├── local-tools.md                      # Opsiyonel yerel CLI reçeteleri (--json/-silent) & API yedekleri
│   ├── infrastructure.md                   # Arketip 1: Yapısal / Teknik (DNS, RDAP, CT, Web)
│   ├── selectors-and-people.md             # Arketip 2: Belirsiz / Kimlik (Handle, Profil, Eşleştirme)
│   ├── media-and-location.md               # Arketip 3: Görsel / Bağlamsal (Medya, Geolocation, Chronolocation)
│   ├── organizations.md                    # Faz 2 Aile 1: Kurumsal / Kâr Amacı Gütmeyen Siciller & Yönetişim
│   └── archives-historical.md              # Faz 2 Aile 2: Web Arşivleri, CDX Fark Analizi & Tarihsel Süreklilik
└── resources/
    ├── module-template.md                  # Faz 2 yeni aileler için standart modül şablonu
    └── report-template.md                  # Kompakt kanıt ve bilinmezler raporu şablonu
```

## Dokümantasyon

- [Mimari ve Tasarım Kaydı (ARCHITECTURE.md)](docs/ARCHITECTURE.md) — REA karşılaştırması, 3 zıt arketipli dikey dilim stratejisi, Faz 2 genişleme yol haritası ve ileride CLI/MCP'ye geçiş yolu.
- [Opsiyonel Yerel Araçlar Rehberi (LOCAL-TOOLS.md)](docs/LOCAL-TOOLS.md) — Bring-Your-Own-Tools Kademe 1–3 kurulum komutları (Windows/macOS/Linux) ve `check_tools.py` kontrolü.
- [Canlı Doğrulama Raporu (VALIDATION.md)](docs/VALIDATION.md) — 6 gerçek, kamuya açık OSINT vakası (altyapı, kimlik, kör görsel konum/zaman, ABD/UK kurumsal sicilleri ve 25 yıllık web arşivi adli analizi) üzerinde canlı ajan testleri ve v0.1.0 → v0.4.1 iyileştirmeleri.
- [Proje Değerlendirmesi ve Eksik Analizi (REVIEW.md)](docs/REVIEW.md) — Amaçlananlar vs. yapılanlar karşılaştırması ve satır-satır denetim bulguları.
- [Kaynak ve Yetenek Odaklı Yapılacaklar Listesi (TODO.md)](docs/TODO.md) — AI'ı kısıtlamadan kullanabileceği somut açık kaynakları, ücretsiz API uç noktalarını ve araçları genişleten önceliklendirilmiş iş listesi.

## Yeni Kategori Aileleri Nasıl Eklenir?

Çekirdek iskelet doğrulandıktan sonra yeni aileler (`organizations`, `archives-historical`, `financial-crypto`, `transport-telemetry`, `regional-registries`) tek bir standart akışla eklenir:
1. `.agents/skills/osint/resources/module-template.md` şablonunu kopyalayıp `.agents/skills/osint/references/<aile>.md` dosyasını oluştur.
2. `.agents/skills/osint/SKILL.md` yönlendirme tablosuna tek satır ekle.
3. `.agents/skills/osint/references/pivot-and-workflows.md` pivot matrisine çapraz bağlantıları ekle.
4. En az bir gerçek, kamuya açık test vakasında canlı doğrulama yap.
