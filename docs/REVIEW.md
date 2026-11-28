# Proje Değerlendirmesi (Review) ve Önceliklendirilmiş Eksik/Geliştirme Analizi

- **Değerlendirme Tarihi:** 2026-11-28
- **İncelenen Sürüm:** `v0.4.1` (Commit `a41f303`)
- **Kapsam:** Başlangıç hedefleri ile mevcut uygulamanın karşılaştırılması, satır-satır iç tutarlılık denetimi, metodolojik/operasyonel boşluklar ve gerekçeli geliştirme önerileri.

> **Stratejik Yönelim Notu:** Bu değerlendirmenin çıktısı olarak hazırlanan aksiyon planı ([TODO.md](TODO.md)), **AI'ı kurallarla kısıtlama değil; doğrudan kullanabileceği açık kaynakları, API uç noktalarını ve araçları vererek yetenek alanını genişletme** ilkesine göre yapılandırılmıştır.

---

## 1. Amaçlananlar vs. Yapılanlar (Hedef–Gerçekleşme Matrisi)

| Başlangıç Amacı | Mevcut Durum (`v0.4.1`) | Değerlendirme |
| :--- | :--- | :--- |
| **1. CLI/kod altyapısına girmeden önce çalışan bir "Saf Skill" iskeleti kurmak** | `.agents/skills/osint/` altında sıfır kod bağımlılıklı, standart Agent Skills formatında 10 dosya (`1.417` satır) üretildi; [SKILL.md](../.agents/skills/osint/SKILL.md) `145` satırda tutuldu. | **Tam Karşılandı.** REA'nın 9.800 dosyalık çalışma zamanı motorunu taklit eden ağır JSON/`ev_<hash>` şemalarından bilinçli olarak kaçınıldı; hafif `[E#]` + otorite + kapsam disiplini modellerde bilişsel yük yaratmadan çalıştı. |
| **2. REA (`morluto/rea`) felsefesini OSINT'in gerçekliğine uyarlamak** | İlk temas tohum triyajı, araçtan bağımsız (*source-neutral*) akışlar, 4'lü epistemik ayrım, 5'li otorite skalası (`A1`–`A5`), *Kapsam ≠ Yokluk*, **Entity Resolution** ve **Erişim Engeli Yedek Merdiveni (Fallback Ladder)** kuruldu. | **Tam Karşılandı.** OSINT'i tersine mühendislikten ayıran 3 temel fark (kimlik belirsizliği, zaman uçuculuğu, düşmanca/kapalı web yüzeyi) doğrudan omurgaya yerleşti. |
| **3. Odaktan ve bölgeden bağımsız (focus- & region-agnostic) bir yapı kurmak** | 3 zıt arketip (`infrastructure`, `selectors-and-people`, `media-and-location`) + 2 Faz 2 ailesi (`organizations`, `archives-historical`) + 5 genel akış (`pivot-and-workflows`) oluşturuldu; modül dışı kurumsal test (Eval 4) kırılmadan geçti. | **Büyük Ölçüde Karşılandı (Kısmi Açık Var).** Mimari odaktan bağımsız çalışıyor; ancak örnekler ve canlı testler ağırlıklı olarak İngilizce/ABD-UK-AB kaynaklarında sınandı. Çok dilli ve Batı dışı açık kaynak ekosistemleri henüz canlı zorlanmadı. |
| **4. Kâğıt üstü değil, gerçek vakalarla ampirik doğrulama yapmak** | 6 bağımsız alt-ajan ile gerçek ve kamuya açık hedeflerde (kör görsel konum/zaman testi dahil) değerlendirme yapıldı; 20'den fazla gerçek sürtünme noktası yakalanıp `v0.1.0 → v0.4.1` arasında düzeltildi ([VALIDATION.md](VALIDATION.md)). | **Güçlü Karşılandı (Negatif Test Eksik).** Pozitif/zengin hedeflerde başarı kanıtlandı; fakat *negatif/çıkmaz sokak*, *kasıtlı dezenformasyon/AI medya* ve *belirsiz girdide durup soru sorma* davranışları henüz canlı test edilmedi. |
| **5. Çakışmasız modülerlik ve temiz yerel git geçmişi** | `main` dalında 5 atomik commit, `0` kırık link/anchor (55 bağlantı denetlendi) ve standart [module-template.md](../.agents/skills/osint/resources/module-template.md) şablonu mevcut. | **Karşılandı (Küçük İç Senkronizasyon Borcu Var).** Satır-satır denetimde 3 küçük metin sürüklenmesi (aşağıda Madde 2.1) tespit edildi; ayrıca doğrulama betiği henüz repoda kalıcı değil. |

---

## 2. Satır-Satır Denetimde Yakalanan Mevcut Küçük Kusurlar (Teknik Borçlar)

Mevcut dosyaların tamamı okunduğunda acil olmayan ama temizlenmesi gereken **4 somut iç pürüz** görüldü:

1. **Entity Resolution Karar Sayısı Uyumsuzluğu (İç Sürüklenme / Drift):**
   - **Tespit:** `v0.2.0` sonrasında [epistemics-and-verification.md](../.agents/skills/osint/references/epistemics-and-verification.md#L85-L90) içine 5. karar olarak `Confirmed Related Entities (Parent / Subsidiary / Same Ecosystem)` eklendi; ancak [selectors-and-people.md](../.agents/skills/osint/references/selectors-and-people.md#L105-L107), [pivot-and-workflows.md](../.agents/skills/osint/references/pivot-and-workflows.md#L85-L87) ve [report-template.md](../.agents/skills/osint/resources/report-template.md#L31) hâlâ yalnızca eski **4 kararı** listeliyor.
   - **Sebep / Risk:** Yalnızca bu dosyaları okuyan bir ajan, ilişkili ama ayrı tüzel/teknik varlıkları zorla `Same` veya `Distinct` kutusuna sokmaya çalışabilir.

2. **`pivot-and-workflows.md` Dosyasının Canlı Testlerde Az Egzersiz Edilmiş Olması:**
   - **Tespit:** 6 canlı testin 4'ünde (Eval 1, 4, 5, 6) kullanıcı soruları önceden maddelendiği için ajanlar [SKILL.md](../.agents/skills/osint/SKILL.md#L74-L75) yönlendirme notuna uyarak `pivot-and-workflows.md` dosyasını haklı olarak atladı.
   - **Sebep / Risk:** İçindeki 5 akış (`triage-seed`, `map-entity-footprint`, `resolve-identity`, `verify-media-or-claim`, `compare-over-time`), tek cümlelik açık uçlu ve çok katmanlı gerçek kullanıcı isteklerinde (*"Şu ekran görüntüsündeki iddiayı ve arkasındaki ağı araştır"*) henüz doğrudan stres testine girmedi.

3. **Arşiv Yönlendirmelerinde Küçük Tekrarlar:**
   - **Tespit:** `archives-historical.md` eklendikten sonra `infrastructure.md` (Step 5) ve `media-and-location.md` (§5) içinde kısa Wayback özetleri kaldı.
   - **Sebep / Risk:** Hızlı tekil kontroller için faydalı olsa da, derin arşiv incelemesi gerektiğinde ne zaman `archives-historical.md` dosyasına geçileceğini tek cümlelik eşikle bağlamak sınırı daha keskin yapar.

4. **Kalıcı Doğrulama Betiği Eksikliği (`scripts/` veya CI Guard):**
   - **Tespit:** Kırık link, GitHub `#başlık-anchor` uyumu, YAML frontmatter ve satır bütçesi kontrolleri her commit öncesi tek seferlik Python komutuyla çalıştırıldı; repoda kalıcı bir dosya olarak durmuyor.
   - **Sebep / Risk:** İleride elle yapılan düzenlemelerde kırık anchor (Eval 2'de yakalanan hata) veya frontmatter kayması (Eval 5'te yakalanan hata) tekrar oluşabilir.

---

## 3. Metodolojik ve Operasyonel Eksikler (Yüksek Öncelikli Eklemeler)

Yeni kategori aileleri eklemeden önce iskeletin sağlamlığını doğrudan artıracak **5 kritik geliştirme alanı**:

### 3.1. Özel Kişi Gizliliği, Veri Sızıntısı (Breach) ve Zarar Önleme Sınırları (PII & Harm Guardrails)
- **Ne eksik?** [SKILL.md](../.agents/skills/osint/SKILL.md) içinde *"Passive and lawful first"* ve *"Never bypass controls"* var; ancak **kamusal kurum/figür/eğitim araştırması** ile **özel bireylerin konut adresi, aile bireyleri, telefon/kimlik numarası ifşası (doxxing)** ve **sızdırılmış veri (breach/paste) işleme sınırı** açıkça çizilmemiş.
- **Neden eklenmeli?** OSINT'te sızıntı/paste kaynakları siber tehdit analizinde sık kullanılırken, ham parola/özel PII verisinin rapora yazılması hem etik/hukuki (KVKK/GDPR) risk doğurur hem de model güvenlik filtreleriyle çatışır. REA'daki *"sadece kural/varlık metaverisini raporla, ham hassas veriyi asla kopyalama"* ilkesinin OSINT karşılığı netleştirilmeli.

### 3.2. Negatif, Tuzak ve "Belirsiz Girdi" Canlı Testleri (Adversarial Validation)
- **Ne eksik?** Mevcut 6 testin tamamı "zengin açık verisi olan hedefler" üzerinde yapıldı.
- **Neden eklenmeli?** Gerçek dünyada bir OSINT skill'inin kalitesini kanıtlayan asıl sınav 3 uç durumdur:
  1. **Belirsiz tohum testi:** *"Mehmet Yılmaz adlı kişiyi araştır"* dendiğinde uydurma veya rastgele profil seçmek yerine `SKILL.md` kural #3 gereği durup ayırt edici bağlam istemesi.
  2. **Dezenformasyon / bağlam dışı medya testi:** Eski bir olaya ait fotoğrafın yeni bir olaymış gibi sunulduğu vakada iddiayı çürütmesi.
  3. **Sıfır bulgu / çıkmaz sokak testi:** Hiçbir açık kaydı olmayan sentetik bir seçicide halüsinasyon üretmeden `Bounded Negative` / `Unknown` diyerek durabilmesi.

### 3.3. Uçucu Kanıt Koruma ve OPSEC Hijyeni (Evidence Preservation & Collection OPSEC)
- **Ne eksik?** Kanıt defteri URL ve UTC zamanı kaydediyor; ancak Berkeley Protocol standardındaki **kanıt bütünlüğü** (indirilen görsel/sayfa için SHA-256 alma, yerel snapshot saklama) ve **aktif arşivleme OPSEC riski** anlatılmıyor.
- **Neden eklenmeli?** Bir URL'yi Wayback *"Save Page Now"*, `urlscan.io` veya üçüncü parti tarayıcılara göndermek hedef sunucuya dışarıdan istek üretir ve araştırmacının hangi URL ile ilgilendiğini açık loglara yazar! Pasif okuma ile aktif arşivleme/tarama tetikleme arasındaki OPSEC farkı mutlaka belgelenmeli.

### 3.4. Çok Dilli ve Farklı Alfabeli Arama Disiplini (Cross-Lingual & Multi-Script OSINT)
- **Ne eksik?** `epistemics-and-verification.md` içinde tek satırlık transliterasyon ipucu dışında, hedef ülkenin kendi dilinde/alfabesinde birincil kaynak arama metodolojisi yok.
- **Neden eklenmeli?** Yalnızca İngilizce sorgularla yapılan araştırmalar, İngilizce konuşulmayan ülkelerdeki `A1`/`A2` resmi sicil ve yerel kaynakları kaçırıp ajanı İngilizce `A4` ikincil özetlere mahkûm eder; ayrıca makine çevirisi özel isimleri ve hukuki terimleri bozabilir.

### 3.5. Uçtan Uca Çalışılmış Tek Bir Referans Örnek (`examples/`)
- **Ne eksik?** `resources/report-template.md` boş şablon sunuyor, ancak doldurulmuş kompakt bir referans çıktı örneği yok.
- **Neden eklenmeli?** Hem projeyi inceleyen bir insanın çıktıyı 30 saniyede anlamasını sağlar hem de daha küçük/hızlı modellerin (`flash` vb.) şablonu yanlış yorumlamasını önler.

---

## 4. Eksik Kategori Aileleri ve Kapsam Genişlemeleri (Orta Vadeli Yol Haritası)

### A. Mevcut Yol Haritasında Planlanan 3 Aile ([ARCHITECTURE.md](ARCHITECTURE.md))

1. **`financial-crypto.md` (Blokzincir ve Açık Finansal İzler)**
   - **Neden önemli?** Blokzincir işlemleri `A1` kesinliğinde gözlemlenir, fakat *"bu cüzdan X kişisine/kurumuna aittir"* iddiası çoğunlukla kırılgan kümeleme sezgilerine (`Inferred`) veya doğrulanmamış etiketlere (`A4`/`A5`) dayanır. Borsa yatırma adresi (deposit address), sıcak cüzdan (hot wallet), köprü (bridge) ve akıllı kontrat etkileşimlerini kişisel cüzdan sanma hatasını önlemek için yüksek değerli bir modüldür.
2. **`transport-telemetry.md` (Havacılık ADS-B ve Denizcilik AIS)**
   - **Neden önemli?** Fiziksel dünyadaki hareketliliği doğrulamanın ana açık kaynağıdır; ancak karasal alıcı boşluklarını *"transponder kasten kapatıldı (dark ship/flight)"* sanmak veya MMSI/çağrı işareti değişimini kalıcı IMO gövde numarasıyla karıştırmak çok yaygın OSINT hatalarıdır.
3. **`regional-registries` → Mimari Revizyon Önerisi (`references/regions/<kod>.md`)**
   - **Neden tek dosya olmamalı?** Tüm ülkelerin açık sicillerini tek bir `regional-registries.md` dosyasına sığdırmak ya 200 satır bütçesini patlatır ya da işe yaramayacak kadar yüzeysel kalır. Bunun yerine ihtiyaç duyulan ülke/bölge için `references/regions/tr.md`, `eu.md` gibi **tak-çıkar yerel adaptörler** (ör. Türkiye için Ticaret Sicili, MERSİS, KAP, EKAP, TürkPatent, Dernek/Vakıf sorguları ve bunların CAPTCHA/üyelik sınırları) şeklinde kurgulamak çok daha temiz ölçeklenir.

### B. Yol Haritasında Henüz Yer Almayan 2 Yeni Boşluk

4. **Siber Maruziyet ve İtibar / Sızıntı Metaverisi (`exposure-and-threats.md` veya `infrastructure` + `selectors` eki)**
   - **Sebep:** Siber güvenlik odaklı OSINT'te pasif port/servis indeksleri (Shodan/Censys pasif özetleri), açık bulut depolama/kod sızıntısı metaverisi, CVE/KEV bağlamı ve sızıntı (breach) varlık doğrulaması kritik yer tutar; ancak aktif tarama ve sızmış veri indirme yasağıyla çok net sınırlandırılması gerekir.
5. **Hukuki Dava Kayıtları, Akademik Ağlar ve Patent İstihbaratı (`legal-and-academic.md` veya mevcut modüllere alt bölüm)**
   - **Sebep:** Ticaret sicilinin veya sosyal medyanın sustuğu noktalarda mahkeme tutanakları (court dockets), tahkim belgeleri, Google Patents / Espacenet buluşçu-adres-kurum bağları ve ORCID/CrossRef ortak yazarlık grafikleri en güvenilir `A1`/`A2` pivot kaynaklarıdır.

---

## 5. Uzun Vadeli Evrim: Saf Skill'den Hibrit Yardımcılara Geçiş Eşiği

Başlangıçta aldığımız **"önce saf skill"** kararı 6 canlı testte tamamen doğrulandı. İleride teknik katmana geçilmek istenirse tüm sistemi bir anda MCP sunucusuna çevirmek yerine **2 kademeli** geçiş en düşük riskli yoldur:

1. **Kademe 1 — Sıfır Bağımlılıklı Küçük Yardımcı Betikler (`.agents/skills/osint/scripts/`):**
   6 canlı testte ajanların her seferinde sıfırdan Python kodu yazdığı 3 tekrarlayan pasif işlem gözlendi:
   - Wayback CDX + gzip-güvenli ham `id_` + `X-Archive-Orig-*` başlık okuyucu
   - Toplu pasif DNS + `rel="related"` takipli RDAP + canlı TLS sertifika özeti
   - Yerel görsel/PDF SHA-256 + temel metadata çıkarıcı
   *(Sebep: Saf skill yapısını bozmadan hız, token tasarrufu ve deterministik çıktı sağlar.)*
2. **Kademe 2 — REA Tarzı Provider-Neutral CLI / MCP Motoru:**
   Ancak tüm modül aileleri oturduktan ve çoklu model testleri tamamlandıktan sonra `[E#]` kayıtlarını, `Coverage` durumlarını ve rate-limit/cache yönetimini otomatikleştiren bir çalışma zamanı katmanına geçilmelidir.

---

## 6. Önerilen Uygulama Sırası (Özet Yol Haritası)

| Öncelik | İş Kalemi | Tahmini Maliyet | Temel Gerekçe |
| :---: | :--- | :---: | :--- |
| **P0** | İç tutarsızlık düzeltmesi (5. Entity Resolution kararı senkronu) + kalıcı `scripts/validate_skill.py` doğrulama betiği | Çok Düşük | Mevcut çekirdekteki sürüklenmeyi sıfırlar ve gelecekteki kırık link/anchor hatalarını otomatik yakalar. |
| **P1** | PII / özel kişi gizliliği & sızıntı sınırı + aktif arşivleme OPSEC kurallarının `SKILL.md` ve `epistemics` içine eklenmesi | Düşük | Hukuki, etik ve operasyonel güvenlik (OPSEC) açısından en kritik koruma katmanı. |
| **P1** | 3'lü Negatif / Tuzak / Belirsiz-Tohum canlı doğrulama testi + açık uçlu `pivot-and-workflows.md` testi | Orta | Skill'in sadece "veri bulmada" değil, "durması gereken yeri bilmede" ve "dezenformasyonu elemede" çalıştığını kanıtlar. |
| **P2** | `financial-crypto.md` ve `transport-telemetry.md` ailelerinin eklenmesi + canlı doğrulanması | Orta | Ana Faz 2 evrensel OSINT kategorilerini tamamlar. |
| **P2** | Çok dilli arama disiplini + modüler bölge paketleri (`references/regions/tr.md` vb.) + 1 adet çalışılmış örnek rapor (`examples/`) | Orta | Global/yerel derinliği ve küçük modellerde çıktı kalitesini artırır. |
| **P3** | Tekrarlayan 3 pasif sorgu için opsiyonel `scripts/` yardımcıları (veya uzun vadede CLI/MCP) | İsteğe Bağlı | Araştırma hızını ve tekrar üretilebilirliği artırır; çekirdek içerik oturduktan sonra yapılmalıdır. |
