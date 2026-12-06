# King Slide Works (川湖科技, TWSE: 2059) – Rakip ve Referans Model Analizi

Hazırlanma / erişim tarihi: **2026-12-06** · Kaynak kimlikleri (S01…) için bkz. `SOURCES_AND_EVIDENCE.csv`

> **Okuma kuralı:** Bu belgede **konsolide brüt marj**, **konsolide net marj** ve **ray-özel (ürün) marjı** ayrı tutulmuştur. King Slide ray-özel marjı kamuya açıklamaz → **Doğrulanamadı**. “Doğrulanmış” = birincil kaynak (TWSE/TPEx resmi açık verisi, patent veritabanı, şirket sitesi). “İkincil” = basın, aracı kurum özeti, blog. “Tahmin” = bu çalışmanın varsayımı.

---

## 1. Kısa özet

| Konu | Bulgu | Durum |
|---|---|---|
| Borsa kodu | TWSE **2059** (kullanıcı notundaki “2206” değil; 2206 San Yang Motor'a aittir) | Doğrulanmış |
| Kuruluş | 1986, mobilya çekmece rayıyla başladı | İkincil |
| 9A2026 gelir | **NT$33,62 milyar** | Doğrulanmış (S01) |
| 9A2026 konsolide brüt marj | **%86,25** (brüt kâr 29,00 / gelir 33,62 milyar NT$) | Doğrulanmış (S01) |
| 9A2026 faaliyet marjı | **%80,0** (faaliyet kârı NT$26,91 milyar) | Doğrulanmış (S01) |
| 9A2026 konsolide net marj | **%66,3** (net kâr NT$22,28 milyar; EPS 233,75) | Doğrulanmış (S01) |
| 2025 gelir / net kâr | NT$17,50 milyar (+%72,8) / NT$9,84 milyar | İkincil (S04) |
| 2025 brüt marj | ~%75,7–76 | İkincil (S04, S05) |
| Ekim 2026 aylık gelir | NT$4,56 milyar (+%191 YoY); 10A kümülatif NT$38,18 milyar (+%170) | Doğrulanmış (S02) |
| Sunucu/AI rayı gelir payı | ~%91 (2025, aracı kurum) – ~%94 (Ağu 2026 yatırımcı toplantı notu) | İkincil, düşük-orta güven (S07, S08) |
| Ray-özel brüt/net marj | Açıklanmıyor | **Doğrulanamadı** |
| AI rayının (GB/VR sınıfı) gelir içindeki ayrı payı | Açıklanmıyor | **Doğrulanamadı** |
| Patent | Şirket 3.000–3.700+ iddia ediyor; Google Patents sorgumuz 3.154 sonuç / 1.403 verilmiş | Kısmen doğrulanmış (S14, S16) |
| ABD fabrikası | Houston; ~26 M USD; 2026 H2 seri üretim, kullanım ~%60 | İkincil (S10) |
| Müşteri | NVIDIA GB/NVL raf platformları, büyük OEM/ODM'ler (Dell, HPE, Supermicro vb. basında anılıyor) | İkincil (S15); müşteri listesi şirket tarafından resmi olarak açıklanmıyor |

### Çeyreklik marj seyri (2026)

| Çeyrek | Gelir (億 NT$ = 100 milyon) | Brüt marj | EPS | Kaynak |
|---|---|---|---|---|
| Q1 2026 | 54,49 (≈NT$5,45 milyar) | %77,74 | 36,58 | İkincil basın (S03) |
| Q2 2026 | 108,3 (≈NT$10,83 milyar) | **%87,42** | 74,38 | İkincil basın |
| Q3 2026 | ≈173,4 (≈NT$17,34 milyar) türetilmiş | ≈%88–89 türetilmiş | ≈122,8 türetilmiş | 9A (S01) – Q1 – Q2 farkı; **türetilmiş** |

Not: Tayvan basını tutarları “億” (100 milyon) ile verir; 54,49 億 = NT$5,449 milyar.
**“%87 brüt marj Nvidia'yı geçti” iddiası** (S09) tek çeyreğe (Q2 2026) dayanır; 9A2026 kümülatif %86,25 ile tutarlıdır, dolayısıyla iddia **doğru ama tek dönemlik** bir veridir. Bu oran **konsolidedir; ray-özel değildir**.

### Neden bu kadar yüksek marj? (yorum, doğrulanmış değil)
1. **Patent duvarı + dava geçmişi** (S11–S13): Çinli rakiplere karşı kazanılmış davalar ikinci kaynağı caydırıyor.
2. **Platform eş-tasarımı:** GB200/GB300 NVL72 rafında ray, raf/şasi ile birlikte tasarlanıyor; OEM onayı yıllar alıyor ve onaylı parça değişimi riskli.
3. **Arz kıtlığı:** 2025–2026'da AI raf hacmi patladığında kapasitesi hazır tek tedarikçi; Nan Juen ikinci kaynak (S18) ama ölçeği ~1/13 (9A2026 gelir 2,54 vs 33,62 milyar NT$).
4. **Düşük malzeme payı:** Çelik + bilya + kaplama maliyeti satış fiyatına göre küçük; fiyat değere (sunucu başına on binlerce USD) göre belirleniyor.

> **Türkiye için çıkarım:** King Slide'ın marjı **ürünün kendisinden çok konumundan** (patent + onay + kapasite) kaynaklanıyor. Aynı rayı üretmek bu marjı getirmez. Yeni bir girişimci bu marja ulaşamaz; gerçekçi hedef, ikinci kaynak/niş segmentte **%25–45 brüt marjdır** (bkz. `SERVER_RAIL_FEASIBILITY.md`).

---

## 2. Ürün yapısı

| Ürün grubu | Açıklama | Kaynak durumu |
|---|---|---|
| Bilyalı sunucu rayları (ball bearing slides) | 2-3 kademeli tam/aşırı açılım, 1U–4U; ör. AE01 ~68 kg, AD01 ~90 kg katalog değerleri (soğuk haddelenmiş çelik) | Katalog (S kodu yok, kingslide.com konteynerden erişilemedi; Scribd katalog kopyası) |
| Takımsız (tool-less) montaj rayları | Kare/yuvarlak delikli raflara vidasız takma | Patent sorgusu: “tool-less” 346 sonuç |
| Kablo yönetim kolu (CMA) | Ray arkasına takılı mafsallı kol | Patent sorgusu: 146 sonuç |
| Ağır yük / GPU rayları | 8U+ GPU sunucuları, 70–100+ kg | Basın; tekil ürün kodları teyit edilmedi |
| Raf seviyesi (rack-scale) AI kızakları | GB200/GB300 NVL72, sıvı soğutmalı compute/switch tray rayları | Basın (S15); teknik detay kamuya açık değil |
| Mobilya/ev uygulama rayları | Tarihî iş kolu; gelir payı küçük | İkincil |
| Sıvı soğutma ile ilgili patent | Sorgumuzda “liquid cooling” + King Slide ray patenti **0 sonuç** (sorgu ifadesine duyarlı) | Patent sorgusu |

**AI rayı vs standart ray (mühendislik farkları – genel bilgi + basın):**
- **Yük:** standart 1U/2U 20–45 kg; GPU sunucu 60–100+ kg; NVL72 compute tray'leri sıvı soğutma hatları ve bara bağlantısıyla hizalama hassasiyeti ister.
- **Sehim ve rijitlik:** uzatılmış konumda sehim (deflection) toleransı; ağır raylarda daha kalın (1,5–2,0 mm) ve yüksek mukavemetli çelik.
- **Hizalama:** sıvı soğutma hızlı bağlantıları (UQD) ve arka bara klipsleri “kör takma” (blind-mate) hizalaması gerektirir → ray + kılavuz pim toleransı kritik.
- **Kilit/emniyet:** uzatılmış konumda kilit, çıkarma kolu, ön/arka kilit; servis sırasında ağır tepsinin düşmemesi.
- **Yüzey:** Zn veya ZnNi kaplama; tuz sisi (ISO 9227) dayanımı müşteri spesifikasyonu.
- Tipik üretim: hassas progresif kalıpta pres + yuvarlanma yolu şekillendirme (roll forming veya pres), punta/perçin, bilya kafesi enjeksiyonu, otomatik montaj, %100 kayma kuvveti testi. **King Slide'ın makine parkı, kalıp maliyeti ve toleransları kamuya açık değil → Doğrulanamadı.**

---

## 3. Testler ve standartlar (King Slide özelinde)
King Slide'ın kendi test protokolleri kamuya açık değildir (**Doğrulanamadı**). Sektörde yaygın olanlar: statik yük (nominal yükün 1,5–3 katı), dinamik çevrim (ör. 10.000–100.000 açma-kapama), tuz sisi, titreşim/şok (taşıma), IEC 62368-1 kapsamında **raya monteli ekipman (SRME)** gereklilikleri. Ayrıntı: `PATENT_AND_CERTIFICATION_REPORT.md`.

---

## 4. Patent ve hukuk
- Google Patents sorgusu (`assignee:King Slide` + slide rail + rack/server, 2026-12-06): **3.154 sonuç, 1.403 verilmiş**; ülke dağılımı US 294, CN 326, TW 330, EP 267, JP 291, DE 35 (S16).
- **Süresi dolmuş eski ABD patentleri (örnek):** US6367899B1, US6585335B2, US6375290B1, US6585337B1, US7554819B2 (CMA, başvuru 2006-01-19), US7520577B2 (başvuru 2006-02-10). Bunlar genel tasarım alanının serbest kısımlarını gösterir ama **yeni tasarımın FTO'su ayrı yapılmalıdır**.
- **Güncel başvurular (örnek):** US20260266097A1, US20260272164A1, US20260215585A1, EP4815650A1.
- **Davalar:** Wuxi Fanya / Asia Pacific CIS aleyhine Nanjing'de kazanılan dava, tazminat için temyiz (S11, S12); 3 Çinli üreticiye dava (S13). Nan Juen'in de dava riskiyle karşı karşıya olduğu basında (S19).
- **Sonuç:** King Slide tasarımlarını kopyalamak **önerilmez**; bu, Avrupa/ABD'de ithalat yasağı ve tazminat riski taşır. Yol: kendi tasarımı + profesyonel FTO.

---

## 5. Rakip karşılaştırması (borsada işlem gören Tayvanlılar)

| Firma | 9A2026 gelir (NT$ milyar) | Brüt marj | Net marj | EPS | AI konumu | Kaynak |
|---|---|---|---|---|---|---|
| King Slide (2059) | 33,62 | %86,3 | %66,3 | 233,75 | Lider, NVIDIA raf platformları | S01 |
| Fositek (6805) | 12,43 | %34,9 | %24,2 | 43,88 | Menteşe (katlanır telefon) + sunucu rayı + UQD | S20 |
| Nan Juen (6584) | 2,54 | %41,7 | %26,2 | 9,45 | GB200 ikinci ray tedarikçisi (S18); AI payı ~%10 (UDN) | S17 |

**Önemli gözlem:** Fositek ve Nan Juen aynı ürün kategorisinde **%35–42** brüt marj elde ediyor. Bu, King Slide'ın %86'sının **sektör normu değil, lider-konum primi** olduğunu gösterir. Türkiye'den gelecek yeni bir oyuncu için referans alınabilecek üst sınır bile Nan Juen seviyesidir ve bu da yıllar sürer.

Diğer küresel rakipler (Accuride International, Jonathan Engineered Solutions, General Devices, Rollon, Chambrelan, Martas, Toploong vb.) → `GLOBAL_COMPETITORS.csv` (26 satır).

---

## 6. Fiyat kanıtları
| Ürün | Fiyat | Tür | Güven |
|---|---|---|---|
| King Slide OEM sözleşme fiyatı | — | **Doğrulanamadı** | — |
| King Slide üretimi Chenbro kit 84H341300-002 | ~50–66 USD | Perakende | Orta |
| King Slide üretimi Dell statik ray (Newegg) | 48,99 USD | Perakende | Orta |
| Dell ReadyRails II (ikinci el) | 80–120 USD | Rakip pazarlama sitesi | Düşük |
| Çin menşeli genel sunucu rayı | ~25 USD/set | B2B liste | Düşük-Orta |

Perakende fiyatlar OEM fiyatı değildir; OEM fiyatlarının perakendenin çok altında olması beklenir (tahmin).

---

## 7. Türkiye için dersler
1. **Kopyalama değil, konumlanma.** Marj patent + onay + kapasiteden geliyor.
2. **İkinci kaynak talebi gerçek:** hiperskaler/ODM'ler tek tedarikçiye bağımlılıktan kaçınıyor (Nan Juen örneği). Ancak ikinci kaynak olmak için bile 12–24 aylık doğrulama gerekir (tahmin).
3. **Avrupa'nın ray üreticisi yok denecek kadar az** (Rittal/Schäfer gibi kabin firmaları rayı Asya'dan veya Avrupa'daki Accuride/Rollon/Chambrelan'dan alıyor – Rittal ORv3 ray seti S35 üretici bilgisi açıklanmıyor). **Bu, kabin üreticileri ve entegratörler üzerinden** girişe alan açar.
4. **Gerçekçi ilk adım:** ağır GPU rayında **mevcut TR teleskopik ray üreticisiyle (Metray, İZRAY, Array)** ortak geliştirme + bağımsız test; NVL72 sınıfı sıvı soğutmalı raf rayı ise orta vadeli (2–3 yıl) hedeftir.
