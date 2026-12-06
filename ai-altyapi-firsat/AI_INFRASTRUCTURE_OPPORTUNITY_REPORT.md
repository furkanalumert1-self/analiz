# Yapay Zekâ Altyapısı Tedarik Zinciri – Türkiye Üretim ve İhracat Fırsatı Araştırması

**Tarih:** 2026-12-06 · **Kapsam:** AI sunucuları ve veri merkezleri için çip/yazılım dışı mekanik ve elektromekanik parçalar · **Referans model:** King Slide Works (TWSE 2059)

**Ek dosyalar:** `KING_SLIDE_COMPETITOR_ANALYSIS.md` · `SERVER_RAIL_FEASIBILITY.md` · `PATENT_AND_CERTIFICATION_REPORT.md` · `INVESTMENT_AND_COST_MODEL.xlsx` · `TURKEY_MANUFACTURERS.csv` (43 firma) · `GLOBAL_BUYERS.csv` (126 firma) · `GLOBAL_COMPETITORS.csv` (26 firma) · `AI_COMPONENT_OPPORTUNITIES.csv` (60 ürün) · `SOURCES_AND_EVIDENCE.csv` (44 kanıt) · `RFQ_TEMPLATE.md` · `OUTREACH_TEMPLATES.md` · `ACTION_PLAN_90_DAYS.md` · `APIFY_USAGE_AND_COST.md` · `data/COMTRADE_ASIA_SHARE_2024_2025.csv`

> **Okuma kuralları.** ✅ = birincil kaynakla doğrulanmış · 🔶 = ikincil kaynak · 🧮 = bu çalışmanın tahmini/varsayımı · ❓ = Doğrulanamadı. Maliyetler, satış fiyatları ve puanlar **tahmindir**; hiçbir üreticiden teklif alınmamıştır. Geniş HS kod toplamları pazar büyüklüğü olarak **kullanılmamıştır.**

---

## 0. Yönetici özeti

1. **King Slide'ın %86 brüt marjı gerçek ama kopyalanamaz.** TWSE resmi verisine göre 9A2026'da gelir NT$33,6 milyar, konsolide brüt marj %86,25, net marj %66,3 ✅. Aynı ürünü yapan Nan Juen %41,7, Fositek %34,9 brüt marjda ✅. Fark ürünün kendisinden değil; **patent duvarı (1.403 verilmiş patent sonucu), NVIDIA/ODM platform onayı ve kapasite** konumundan geliyor.
2. **Türkiye'de doğrulanmış AI sunucu rayı üreticisi bulunamadı (Kategori A = 0).** Ancak ağır endüstriyel teleskopik ray (Metray, 35–160 kg), mobilya bilyalı ray (İZRAY–İzmir, Array, Samet, ASK Rolly, Minnes), progresif kalıp (İzmir Kalıp–Manisa) ve güçlü sunucu kabini üreticileri (Racksis, Formrack, Canovate, Estap) var.
3. **Standart sunucu rayı Türkiye'de üretilebilir ama ihracatta rekabetçi değil** (Çin liste fiyatı ~25 USD/set 🔶; TR tahmini @10k set/yıl 18 USD 🧮, ince marj). **Ağır GPU rayı (≥70 kg) koşullu fırsat**; NVL72 sınıfı sıvı soğutmalı raf rayı kısa vadede gerçekçi değil.
4. **En yüksek puanı alan fırsatlar ray değil, sıvı soğutmanın “basit metal” parçaları:** paslanmaz damlama tepsisi (78/100), CDU/manifold braketleri (75), CDU paslanmaz kollektör alt montajları (72), rack manifoldu (69). Düşük sermaye, düşük patent riski, Türkiye'nin paslanmaz/sac kabiliyeti ve Avrupa'da büyüyen DLC talebi.
5. **Türkiye zaten güçlü bir “rack/kabin” ihracatçısı:** Almanya'nın 9403.10 (metal ofis mobilyası/rack – CBP kararlarıyla sunucu rack'leri bu koda giriyor) ithalatında Türkiye payı **%15,7 (2025)** ✅. Bu kanal ray ve aksesuar satışı için kullanılabilir.
6. **25.000 USD ile önerilen odak:** sıvı soğutma paslanmaz fabrikasyonu (drip tray + manifold/CDU braketleri) ile hızlı müşteri doğrulaması + paralelde ağır GPU rayının Türk ray üreticisiyle ortak geliştirme numunesi.

---

## 1. Yöntem ve veri kaynakları
- **Apify** (`google-search-scraper`, `website-content-crawler`): 10 çalıştırma, ≈0,98 USD (bütçe 20 USD) – `APIFY_USAGE_AND_COST.md`.
- **Birincil resmi veriler:** TWSE/TPEx OpenAPI (finansallar), UN Comtrade (ticaret), US CBP CROSS (tarife kararları), Google Patents (patent sayımları), firma web siteleri (adres, kapasite beyanı).
- **İkincil:** Tayvan finans basını, DigiTimes, Taipei Times, sektör blogları – her biri `SOURCES_AND_EVIDENCE.csv` içinde güvenilirlik notuyla.
- **Sınırlar:** kingslide.com konteynerden erişilemedi; Eurostat/USITC DataWeb/ITC TradeMap/TÜİK doğrudan sorgulanmadı (Comtrade ile ikame edildi); ticari pazar raporları yalnız özet sayfalarından okundu.

---

## 2. King Slide – özet (detay: `KING_SLIDE_COMPETITOR_ANALYSIS.md`)

| Metrik | Değer | Durum |
|---|---|---|
| 9A2026 gelir | NT$33,62 milyar | ✅ S01 |
| 9A2026 konsolide brüt marj | %86,25 | ✅ S01 |
| 9A2026 faaliyet / net marj | %80,0 / %66,3 | ✅ S01 |
| 2025 gelir, brüt marj, net marj | NT$17,50 milyar · ~%75,7 · ~%56,2 | 🔶 S04, S05 |
| Q2 2026 brüt marj (“Nvidia'yı geçti” iddiası) | %87,42 – tek çeyrek | 🔶 S09; 9A ile tutarlı |
| Sunucu işinin gelir payı | ~%91 (2025) – ~%94 (2026) | 🔶 düşük-orta güven |
| **Ray-özel brüt/net marj** | açıklanmıyor | ❓ |
| AI rayının ayrı payı | açıklanmıyor | ❓ |
| Patent sorgusu (Google Patents) | 3.154 sonuç, 1.403 verilmiş | ✅ S16 (sorgu bazlı) |
| Davalar | Çinli rakiplere karşı kazanılmış dava, temyiz | 🔶 S11–S13 |
| ABD fabrikası | Houston, 2026 H2 seri üretim | 🔶 S10 |

---

## 3. Küresel sunucu rayı üreticileri (detay: `GLOBAL_COMPETITORS.csv`, 26 satır)
Tayvan: King Slide, Nan Juen, Fositek, Martas · Çin: Asia Pacific CIS (Wuxi), MetrixSlide, Toploong, Hunan Kaijialianyun, Shenzhen Innovision · ABD: Accuride International, Jonathan Engineered Solutions, General Devices, RackSolutions (aksesuar), Hammond (CA/US), nVent (Schroff) · Avrupa: Rollon (IT), Chambrelan (FR), Fulterer (AT), SCHOCK (DE), Thomas Regout (NL), Hettich (DE) · Japonya: Sugatsune · Kore: Jeonhan/Slideone · Diğer: CompX Waterloo · Türkiye: Metray (endüstriyel). **Üretici ve distribütörler CSV'de ayrı işaretlenmiştir.**

---

## 4. Türkiye üretici haritası (detay: `TURKEY_MANUFACTURERS.csv`, 43 satır)

| Kategori | Sayı | Öne çıkanlar |
|---|---|---|
| **A – doğrulanmış AI sunucu rayı üreticisi** | **0** | Bulunamadı |
| **B – ağır hizmet teleskopik ray** | 2 (aynı grup) | **Metray** (Dilovası/Kocaeli; 35–160 kg, 27–75 seri) · **Metin Akın Metal** (aynı adres/telefon) |
| **C – potansiyel fason/ortak üretici** | 36 | **İZRAY** (Torbalı/İzmir, 3.500 m², bilyalı ray) · **İzmir Kalıp** (Manisa, progresif/transfer kalıp, 17.000+ m²) · Array · Samet · Minnes · ASK Rolly · Racksis · Formrack · Canovate · Estap · Güneş Paslanmaz (Aliağa) · YCS Metal Form (rollform) · TKG, Coşkunöz (Bursa) · Ardıç · Mekaline … |
| **D – distribütör/ithalatçı** | 5 | Fastenfix, Onurfix, GSF/Sliding Systems, BIBUS, Rultek |

**İzmir/Ege bölgesi:** 16 firma (İZRAY, İzmir Kalıp, Atesan, YCS, Güneş Paslanmaz, Novi Metal, Oray, Kromsan, Baran CNC, Sitemak …). İzmir'de ray + kalıp + kaplama + paslanmaz + CNC zinciri **bir bölgede kurulabilir** (doğrulama ziyareti gerekli).

---

## 5. Fizibilite ve maliyet (detay: `SERVER_RAIL_FEASIBILITY.md`, `INVESTMENT_AND_COST_MODEL.xlsx`)

Birim maliyet 🧮 (USD/set, AB'ye teslim):

| Hacim/yıl | P1 Standart | P2 Ağır GPU | P3 Sıvı soğutmalı AI |
|---|---|---|---|
| 1.000 | 53,7 | 99,9 | 174,3 |
| 10.000 | 18,3 | 36,2 | 65,6 |
| 50.000 | 14,4 | 29,4 | 54,1 |
| 100.000 | 13,7 | 28,1 | 51,8 |
| Hipotez fiyat | 24 | 65 | 150 |

5 iş modeli (private label, ortak geliştirme, fason, fason+kendi kalıbı, kendi fabrikası) başlangıç sermayesi, işletme sermayesi, kalıp, MOQ, nakit döngüsü, brüt marj ve başabaş ile Excel'de karşılaştırılmıştır.

---

## 6. Patent ve sertifikasyon (detay: `PATENT_AND_CERTIFICATION_REPORT.md`)
- En riskli alanlar: takımsız montaj, kilit/çıkarma mekanizması, CMA, sıvı soğutmalı raf hizalaması.
- Zorunlu: RoHS, REACH Md.33; fiilen zorunlu: IEC/UL 62368-1 SRME (sunucu üreticisinin testi), EIA-310/IEC 60297, ISO 9001. İsteğe bağlı: OCP ORv3, UL 2416, GR-63-CORE, IATF 16949.

---

## 7. 60 ürün kategorisi ve puanlama (detay: `AI_COMPONENT_OPPORTUNITIES.csv`)

**Puanlama modeli (/100):** TR üretilebilirlik 20 · Asya bağımlılığı 15 · AI talebi 15 · düşük capex 15 · brüt marj 10 · düşük rekabet 10 · ilk müşteri kolaylığı 10 · düşük patent/sertifika riski 5.
Asya puanı **UN Comtrade 2025 ABD ve Almanya ithalatındaki Asya payı ortalamasından** türetildi (≥60%→15, 45–60→12, 30–45→9, 15–30→6, <15→3). HS 8473.30 (GPU kartı vb. elektronik içerdiği için) kullanılmadı → 9/15 temkinli puan. Comtrade'de sorgulanmayan kodlara nötr 8/15 verildi ve **“DÜŞÜK GÜVENİLİRLİK”** işaretlendi. Diğer bileşenler **yargısal puandır** (CSV'de gerekçe sütunu var).

| Sıra | Ürün | Puan | Not |
|---|---|---|---|
| 1 | Paslanmaz damlama/sızıntı tepsisi (DLC rafları) | **78** | Düşük capex, düşük patent riski |
| 2 | CDU ve manifold montaj braketleri | 75 | Build-to-print |
| 3 | Rack montaj kulakları / 19'' adaptör braketleri | 72 | CBP N303516: 8302.42.3065 |
| 4 | CDU paslanmaz boru/kollektör alt montajları | 72 | Kaynak prosedür onayı gerekir |
| 5 | Statik L-ray / raf braketi | 71 | |
| 6 | Raf içi kablo organizer | 71 | Emtia riski |
| 7 | PDU gövdesi ve braketi (sac) | 70 | |
| 8 | Sızıntı sensörü kablo tutucuları | 70 | Tek başına iş modeli zayıf |
| 9 | Ray montaj aksesuar kiti | 70 | |
| 10 | Sıvı soğutma rack manifoldu (paslanmaz) | 69 | Basınç/sızdırmazlık testi |
| … | Ağır GPU sunucu rayı | 59 (41.) | Talep çok yüksek ama patent/onay/capex düşürüyor |
| … | Sıvı soğutmalı AI raf rayı | 57 (47.) | |
| … | Standart bilyalı sunucu rayı | 53 (58.) | Çin rekabeti |

> Puanlar karar destek amaçlıdır; düşük güvenilirlik işaretli satırlar teklif ve müşteri görüşmesiyle güncellenmelidir. **Yüksek puan = düşük giriş bariyeri**, **büyük pazar anlamına gelmez.**

---

## 8. Asya bağımlılığı (UN Comtrade, 2025 ithalat, Asya payı %) ✅

| HS6 | Tanım (proxy olduğu ürün) | ABD | Almanya | Not |
|---|---|---|---|---|
| 8302.42 | Mobilya için adi metal donanım (sunucu rayı/braket – CBP N303516, N179035) | **70,3** (Çin 40,3, Tayvan 14,5) | 22,5 | Ray için en yakın kod; bağlayıcı karar gerekli |
| 8302.50 | Şapka askısı, braket vb. | 82,0 | 68,8 | |
| 8473.30 | Bilgisayar parçaları | 94,8 | 82,8 | **Kullanılmadı** – GPU kartı/anakart içerir; ABD ithalatı 2025'te 89,4 milyar USD (2024: 54,3) |
| 9403.10 | Ofis metal mobilyası (sunucu rack'leri – CBP N307172, N302029) | 38,4 | 34,4 | **Türkiye DEU payı %15,7** |
| 7326.90 | Diğer demir/çelik eşya (tepsi, braket) | 48,3 | 23,2 | |
| 7616.99 | Diğer alüminyum eşya | 49,3 | 24,0 | |
| 8481.80 | Vanalar | 44,6 | 22,3 | |
| 8419.50 | Isı eşanjörleri | 36,6 | 12,9 | Hollanda'da Türkiye payı %25,3 |
| 7407.10 | Rafine bakır çubuk/profil (bara) | 30,9 | 12,7 | |
| 7307.29 | Paslanmaz boru bağlantı parçaları | 59,2 | 22,6 | Manifold proxy'si |
| 7412.20 | Bakır alaşım bağlantı parçaları | 62,6 | 17,8 | Bara klipsi proxy'si |

**Yorumlar:**
- **ABD, Asya'ya Avrupa'dan çok daha bağımlı** (8302.42'de %70 vs %22,5). ABD'de Çin menşeli 9403.10 ürünlerine Sec.301 ek %25 vergi uygulandığı CBP N307172'de belirtilmiştir ✅ → Türkiye için ABD'de fiyat avantajı potansiyeli. Ancak ABD tarafındaki güncel ek tarifeler (Türkiye dahil) teklif aşamasında **ayrıca teyit edilmelidir.**
- Bu oranlar **kod düzeyindedir**; sunucu rayının kendi Asya payı ❓ (ayrı istatistik yok).
- **Türkiye 2024 ihracatı ✅:** 8302.42 139,5 M USD · 9403.10 114,3 M USD (DE 33,2 M; FR 15,7; NL 10,3) · 7326.90 1.035,6 M USD · 8481.80 609,9 M USD · 8419.50 154,4 M USD · 7616.99 435,5 M USD.
- **Nearshoring sinyalleri 🔶:** Tayvanlı ODM'lerin Meksika'ya (Chihuahua) kayması (S31), King Slide'ın Houston fabrikası (S10), Avrupa'da Nebius (Finlandiya 75 MW, S30) gibi AI kapasite yatırımları, Vertiv'in EMEA sıvı soğutma genişlemesi (S44).
- **Pazar büyüklüğü:** sıvı soğutma pazarı tahminleri kaynaklar arasında çok farklıdır (S29) → tek bir rakam kullanılmadı.

---

## 9. Potansiyel alıcılar ve tedarik zinciri katmanları (detay: `GLOBAL_BUYERS.csv`, 126 firma)

Ülke dağılımı: ABD 49 (+ karma 5) · Almanya 18 (+2) · İngiltere 10 (+1) · Hollanda 7 · Fransa 7 · İrlanda 5 · İsveç 4 (+1) · Finlandiya 4 · Belçika 3 · Norveç 3 · Tayvan ODM'leri (ABD/Meksika tesisleri) 6.

### Tier analizi – kim rayı gerçekten satın alır?
| Katman | Örnek | Rayı kimden alır? | Türk girişim için erişim |
|---|---|---|---|
| **Tier-0 hiperskaler** (Google, Meta, Microsoft, AWS) | Kendi tasarımı | ODM'ye tanımlar; ray tedarikçisini ODM/OEM ile onaylar | ❌ Çok zor (yıllar) |
| **Tier-1 OEM/ODM** (Dell, HPE, Supermicro, Foxconn, Wiwynn, Quanta) | Onaylı tedarikçi listesi (AVL) | King Slide, Nan Juen, Accuride | ❌ İlk yıllarda gerçekçi değil |
| **Tier-2 orta ölçek OEM / kabin üreticisi** (Thomas-Krenn, 2CRSi, Schäfer, Prism, Rittal) | Kısmen kendi ray seçimi | Asya + Avrupa ray üreticileri | ⚠️ Mümkün – 6–18 ay |
| **Tier-3 entegratör, rack aksesuar, sıvı soğutma** (Boston, Broadberry, RackSolutions, Asperitas, Iceotope, Chilldyne) | Build-to-print ve katalog | Yerel/Asya fabrikatörler | ✅ **İlk müşteri için en uygun** |

> **Büyük OEM'lerin rayı doğrudan yeni tedarikçiden almadığı varsayılmalıdır.** Dell/HPE gibi firmalar rayı ODM veya onaylı ray tedarikçisiyle birlikte kalifiye eder.

### İlk 20 hedef müşteri (orta ölçek, ilk sipariş için daha kolay) 🧮
| # | Firma | Ülke | Neden |
|---|---|---|---|
| 1 | RackSolutions | ABD | Ray/raf aksesuar markası – build-to-print |
| 2 | Kendall Howard | ABD | Rack/kabin üreticisi |
| 3 | Schäfer IT-Systems | Almanya | Rack/DC altyapısı |
| 4 | Lehmann IT | Almanya | Rack üreticisi |
| 5 | Thomas-Krenn.AG | Almanya | Sunucu üreticisi |
| 6 | 2CRSi | Fransa | Sunucu OEM, sıvı soğutmalı sistemler |
| 7 | OVHcloud | Fransa | Kendi sunucusu + su soğutması |
| 8 | Prism Enclosures | İngiltere | Kabin üreticisi |
| 9 | EDP Europe | İngiltere | Containment/rack |
| 10 | Cannon Technologies | İngiltere | Rack/kabin |
| 11 | Boston Limited | İngiltere | Sunucu kurucu |
| 12 | Broadberry Data Systems | İngiltere | Sunucu kurucu |
| 13 | Asperitas | Hollanda | Daldırma soğutma tankları |
| 14 | Lanrack | Hollanda | Kabin markası |
| 15 | Iceotope | İngiltere | Hassas sıvı soğutma |
| 16 | Cooltera | İngiltere | CDU üreticisi |
| 17 | Cloud&Heat Technologies | Almanya | Sıcak su soğutmalı DC |
| 18 | Chilldyne | ABD | Negatif basınçlı DLC |
| 19 | LiquidStack | ABD | Daldırma/DLC |
| 20 | Microway | ABD | HPC/GPU kurucu |

Her firmanın web sitesi, ihtiyaç kanıtı, tedarikçi başvuru sayfası (doğrulanabildiyse) ve kurumsal iletişim sayfası CSV'dedir; HTTP ile kontrol edilemeyenler “Doğrulanamadı” işaretlidir.

---

## 10. Bütçeye göre en iyi 3 fırsat (detay: Excel “Butce_Firsatlari”) 🧮

| Bütçe | #1 | #2 | #3 |
|---|---|---|---|
| **5k USD** | Paslanmaz drip tray – aracı/fason (birim ~38→60 USD, BK %37) | Rack kulak/L-ray – aracı (~4,5→9) | Kablo organizer/körleme paneli (~3→6) |
| **10k USD** | Drip tray private label + fason (~35→60, %42) | CDU/manifold braketleri – fason (~12→22, %45) | Statik L-ray + aksesuar kiti (~7→13) |
| **25k USD** | **Rack manifoldu prototip + drip tray seti (~420→700, %40)** | CDU paslanmaz kollektör alt montajı (~280→450, %38) | Ağır GPU rayı ortak geliştirme numunesi (~48→65, %26) |
| **50k USD** | Manifold + drip tray + braket paketi | Ağır GPU rayı ortak geliştirme | Bakır busbar + topraklama barası (~18→30) |
| **100k USD** | Ağır GPU rayı fason + kısmi kendi kalıbı (36→65, %44 @10k) | Sıvı soğutma metal ürün ailesi | Kabin aksesuar ihracat paketi |
| **250k USD** | Ağır GPU + sıvı soğutmalı ray programı (29→65 @50k) | Manifold/CDU alt montaj hücresi (TIG/orbital kaynak + basınç testi) | Kabin + ray entegre çözüm (TR kabin üreticisiyle) |

İlk satışa kadar süre: fabrikasyon parçalarda **2–6 ay**, raylarda **6–15 ay** (müşteri onayı).

### Aylık 10.000 USD net kâr için gereken hacim 🧮
Varsayım: aylık sabit gider 4.000 USD, %25 kurumlar vergisi → gereken aylık brüt kâr ≈ **17.333 USD**.

| Ürün | Brüt kâr/birim | Gereken hacim |
|---|---|---|
| P1 standart ray @10k | 5,7 USD | ~3.030 set/ay |
| P2 ağır GPU rayı @10k | 28,8 USD | **~600 set/ay** |
| P3 sıvı soğutmalı ray @10k | 84,4 USD | ~205 set/ay |
| Rack manifoldu (700 USD, BK 280) | 280 USD | **~62 adet/ay** |
| Drip tray (60 USD, BK 25) | 25 USD | ~690 adet/ay |
| CDU kollektör alt montajı (450, BK 170) | 170 USD | ~102 adet/ay |

---

## 11. 90 günlük plan
Ayrıntı ve Go/No-Go kriterleri: `ACTION_PLAN_90_DAYS.md`. Özet: **0–30** üretici teklifleri + alıcı keşfi (Go: ≥2 teklif, ≥3 alıcı ihtiyacı) → **30–60** prototip + bağımsız test (Go: test geçti, ≥1 alıcı numune değerlendiriyor) → **60–90** ilk PO ve çerçeve sözleşme (Ölçekle: ≥5.000 USD PO ve ≥%25 brüt marj).

---

## 12. Sonuç: 10 sorunun cevabı

**1. Türkiye'de King Slide benzeri sunucu rayları üretilebilir mi?**
**Fiziksel olarak evet, ticari olarak kısmen.** Teleskopik bilyalı ray, progresif kalıp, kaplama ve ısıl işlem kabiliyeti Türkiye'de var (Metray, İZRAY, Array, İzmir Kalıp). Standart ray ihracatta Çin ile rekabet edemez; **ağır GPU rayı** niş ve ikinci kaynak olarak mümkündür. NVL72 sınıfı sıvı soğutmalı AI raf rayı için patent, hizalama hassasiyeti ve OEM onayı nedeniyle **kısa vadede hayır**. King Slide'ın %86 marjı tekrarlanamaz; gerçekçi hedef %25–45.

**2. Türkiye'de doğrulanmış sunucu rayı üreticisi var mı?**
**Hayır, bulunamadı** (Kategori A = 0). En yakını Kocaeli'deki **Metray** (endüstriyel ağır hizmet teleskopik ray, 35–160 kg). Kabin üreticileri (Racksis, Formrack vb.) rayı üretmiyor; aksesuar olarak tedarik ediyor (ray tedarikçileri ❓).

**3. İlk görüşülecek 3 Türk üretici?**
1) **Metray / Metin Akın Metal** (Dilovası, Kocaeli) – ağır ray kabiliyeti. 2) **İZRAY A.Ş.** (Torbalı, İzmir) – bilyalı ray hattı, İzmir önceliği. 3) **İzmir Kalıp** (Manisa OSB) – progresif kalıp ve seri pres. Yedek: Array (kalıphane + ray), Racksis/Formrack (kabin ortağı ve ilk yerli alıcı), Güneş Paslanmaz (sıvı soğutma kulvarı).

**4. Prototip için gereken sermaye?** 🧮
Ağır GPU rayı: **15.000–35.000 USD** (tasarım, yumuşak kalıp/prototip 20 set, bağımsız lab testi, ön FTO). Sıvı soğutma paslanmaz parçaları: **5.000–15.000 USD**.

**5. Seri üretim için gereken sermaye?** 🧮
Ortak geliştirme (kalıp üreticide): **50.000–60.000 USD** (başlangıç + işletme sermayesi). Fason + kendi kalıbı: **~200.000–300.000 USD** (kalıp 160k + işletme sermayesi 60k + başlangıç 60k). Kendi fabrikası: **1,5–3 M USD+**.

**6. Avrupa ve ABD'de ilk 20 müşteri?**
§9 tablosu: RackSolutions, Kendall Howard, Schäfer IT-Systems, Lehmann IT, Thomas-Krenn, 2CRSi, OVHcloud, Prism Enclosures, EDP Europe, Cannon Technologies, Boston Limited, Broadberry, Asperitas, Lanrack, Iceotope, Cooltera, Cloud&Heat, Chilldyne, LiquidStack, Microway. (Satın alma kararlarının gerçek sahibi görüşmede doğrulanmalı.)

**7. Daha düşük sermaye ama daha yüksek potansiyelli ürünler?**
Sıvı soğutma paslanmaz parçaları: **drip tray, CDU/manifold braketleri, CDU kollektör alt montajları, rack manifoldu**; ayrıca rack montaj kulakları/L-raylar ve PDU gövdeleri. Bunlar puanlamada raylardan 10–25 puan yüksek.

**8. En iyi 10 AI altyapı parçası (puana göre)?**
Drip tray (78) · CDU/manifold braketleri (75) · rack montaj kulakları (72) · CDU paslanmaz kollektör alt montajı (72) · statik L-ray (71) · raf içi kablo organizer (71) · PDU gövdesi/braketi (70) · sızıntı sensörü tutucuları (70) · ray montaj aksesuar kiti (70) · rack manifoldu (69).

**9. 25.000 USD ile neye odaklanmalı?**
**Sıvı soğutma paslanmaz fabrikasyonu** (rack manifoldu prototipi + drip tray + braket seti) ile Avrupa'daki DLC/daldırma/CDU firmalarına build-to-print teklif; bütçenin ~%70'i. Kalan ~%30 ile ağır GPU rayının Metray veya İZRAY ile **ortak geliştirme numunesi** ve ön FTO. Kendi kalıbına veya makineye para harcanmamalı.

**10. Yarından itibaren hangi adımlar?**
1) NDA şablonu hazırla, Metray, İZRAY, İzmir Kalıp, Güneş Paslanmaz, Array, Racksis'i ara (bu hafta). 2) `OUTREACH_TEMPLATES.md` ile §9'daki 20 alıcıya kurumsal kanallardan ulaş; hedef: 2 hafta içinde 8 keşif görüşmesi. 3) Gümrük müşavirinden 8302.42/8473.30 sınıflandırma görüşü al. 4) `RFQ_TEMPLATE.md` ile ≥6 teklif topla; Excel'i gerçek tekliflerle güncelle. 5) Gün 30'da Go/No-Go #1 kararını ver.

---

## 13. Bilinmeyenler / doğrulanması gerekenler
- King Slide ray-özel marjı, AI rayı payı, OEM fiyatları ❓
- Türk ray üreticilerinin yuvarlanma yolu sertleştirme ve otomatik montaj kabiliyeti ❓
- Metray ile Metin Akın Metal'in kurumsal ilişkisi (aynı adres/telefon) – doğrulanmalı
- Sunucu rayının AB/ABD'de kesin tarife pozisyonu – bağlayıcı tarife bilgisi (BTI/CBP ruling) önerilir
- Türk menşeli ürünlere ABD'de uygulanan güncel ek gümrük vergileri
- Alıcıların ray/sac parça satın alma kararlarını kimin verdiği (OEM mi, ODM mi, kabin üreticisi mi)
