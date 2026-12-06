# Sunucu Rayı Fizibilitesi – Türkiye'de Üretim

Tarih: **2026-12-06** · Hesap modeli: `INVESTMENT_AND_COST_MODEL.xlsx` (formüller ve sarı varsayım hücreleri düzenlenebilir)

> **Uyarı:** Bu belgedeki **tüm maliyetler TAHMİNDİR**. Hiçbir Türk üreticiden henüz teklif alınmamıştır. Doğrulanmış fiyatlar yalnızca “Fiyat kanıtları” bölümünde yer alır ve **perakende/liste fiyatıdır; OEM sözleşme fiyatı değildir.** Set = sol + sağ ray (+ braketler).

---

## 1. Ürün tanımları

| Kod | Ürün | Tipik yük | Malzeme | Ana zorluk |
|---|---|---|---|---|
| **P1** | Standart bilyalı sunucu rayı (1U/2U, 3 kademe, tam açılım) | 30–45 kg | DC01/SPCC soğuk haddelenmiş çelik, Zn kaplama | Çin fiyatıyla rekabet |
| **P2** | Ağır GPU sunucu rayı (4U–8U) | ≥70 kg | Daha kalın çelik, yuvarlanma yolu ısıl işlem | Sehim, kilit emniyeti, müşteri testi |
| **P3** | Yüksek kapasiteli sıvı soğutmalı AI raf rayı | NVL72 sınıfı tepsiler | HSLA çelik, ZnNi kaplama, hizalama elemanları | Blind-mate hizalama toleransı, patent, OEM onayı |

---

## 2. Maliyet kalemleri (BOM özeti – tahmin)

| Kalem | P1 | P2 | P3 |
|---|---|---|---|
| Ray profil çeliği | 2,4 kg × 0,85 USD | 4,6 kg × 0,85 | 5,8 kg × 0,95 (HSLA) |
| Braketler | 0,6 kg | 1,2 kg | 1,6 kg |
| Çelik bilya | 160 × 0,004 USD | 320 × 0,005 | 420 × 0,006 |
| Bilya kafesi | 4 × 0,08 | 6 × 0,12 | 8 × 0,15 |
| Kilit/emniyet | 2 × 0,45 | 2 × 0,90 | 2 × 2,00 |
| Hizalama elemanı | — | — | 2 × 1,50 |
| Bağlantı elemanları | 0,35 | 0,60 | 0,90 |
| Isıl işlem | — | 2,0 kg × 0,60 | 2,5 kg × 0,60 |
| Kaplama | Zn 0,45 USD/kg | Zn | ZnNi 0,90 USD/kg |
| Pres / CNC (35 USD/makine-saat) | 3 dk / 0,5 dk | 5 / 1,5 dk | 7 / 3 dk |
| Montaj (9 USD/saat; hacme göre) | 14→6 dk | 22→10 dk | 32→15 dk |
| Kalite kontrol | 1,5 dk | 3 dk | 5 dk |
| Rutin test / ambalaj | 0,20 / 0,90 | 0,60 / 1,60 | 1,50 / 2,50 |
| Fire %8, genel gider %10, garanti %1 | ✓ | ✓ | ✓ |
| Kalıp/fikstür (3 yıl amortisman) | 90.000 USD | 160.000 USD | 260.000 USD |
| Yıllık test/doğrulama programı | 8.000 USD | 15.000 USD | 30.000 USD |
| Lojistik TR→AB | 1,0 USD/set | 1,8 | 3,0 |

## 3. Birim maliyet (USD/set, AB'ye teslim, tahmin)

| Hacim (set/yıl) | P1 | P2 | P3 |
|---|---|---|---|
| 1.000 | 53,74 | 99,87 | 174,26 |
| 10.000 | 18,27 | 36,17 | 65,64 |
| 50.000 | 14,42 | 29,42 | 54,14 |
| 100.000 | 13,70 | 28,05 | 51,79 |

**Kalıp amortismanı düşük hacimde baskındır:** 1.000 sette P2 için set başına 53 USD kalıp payı vardır. Bu yüzden ilk yıl **kalıbı üreticinin taşıdığı (ortak geliştirme) veya mevcut kalıpların uyarlandığı** modeller önerilir.

## 4. Hedef fiyat ve marj (hipotez)

| | P1 | P2 | P3 |
|---|---|---|---|
| Hipotez satış fiyatı | 24 USD | 65 USD | 150 USD |
| Dayanak | Çin liste ~25 USD/set (S32) | Perakende King Slide/Dell rayları 49–66 USD (S kanıtları) altında, ikinci kaynak indirimi | Kamuya açık fiyat **yok** – yüksek belirsizlik |
| Brüt marj @10k | %24 | %44 | %56 |
| Brüt marj @50k | %40 | %55 | %64 |
| 1.000 sette | **zarar** | **zarar** | **zarar** |

### Aylık 10.000 USD net kâr için gereken hacim
Formül: `(10.000 / (1 – %25 vergi) + 4.000 USD aylık sabit gider) / set başı brüt kâr`

| Ürün | @10k birim maliyetle | @50k birim maliyetle |
|---|---|---|
| P1 | ~3.030 set/ay (36.300/yıl) | ~1.810 set/ay (21.700/yıl) |
| P2 | ~600 set/ay (7.200/yıl) | ~490 set/ay (5.850/yıl) |
| P3 | ~205 set/ay (2.470/yıl) | ~180 set/ay (2.170/yıl) |

Yorum: P2/P3'te gereken hacim küçük görünür, **ancak bu hacmin satılabilmesi müşteri onayına bağlıdır**; 10k set/yıl birim maliyeti varsayımı 7.000 set/yılda tam geçerli değildir (Excel'de değiştirilebilir).

## 5. Türkiye'de “üretilebilir” mi, “rekabetçi” mi?

| Ürün | Üretilebilir mi? | Rekabetçi mi? | Gerekçe |
|---|---|---|---|
| P1 | **Evet** – İZRAY, Array, Samet, ASK Rolly mobilya bilyalı ray hatlarına sahip | **Hayır (ihracatta)** | Çin liste ~25 USD; TR @10k tahmini 18 USD ama marj ince, müşteri ödemesi ve ürün çeşitliliği (her şasiye farklı braket) maliyeti artırır. Yerel kabin üreticilerine (Racksis, Formrack) **yurt içi ikame** olarak sınırlı fırsat. |
| P2 | **Evet, koşullu** – Metray (35–160 kg endüstriyel teleskopik ray) kabiliyeti en yakın; yuvarlanma yolu sertleştirme ve otomatik montaj eksikleri doğrulanmalı | **Muhtemelen (niş)** | Ağır endüstriyel teleskopik ray Avrupa'da da pahalı (Rollon, Chambrelan). Entegratör/kabin üreticisi segmentinde 14 gün teslim + AB'ye yakınlık avantajı. |
| P3 | **Şimdilik hayır** | **Hayır (kısa vadede)** | NVIDIA/ODM platform onayı, patent yoğunluğu, ±0,1 mm sınıfı hizalama (tahmin) ve ODM'lerin Tayvan/Meksika'daki montaj üsleri. 2–3 yıllık hedef. |

## 6. Üretim süreci ve makine ihtiyacı (P2 için)

1. **Malzeme:** DC01/DC04 veya S355MC/S420MC (HSLA) şerit, 1,2–2,0 mm; dilme hizmeti (Meko Metal, Demirsan – Torbalı).
2. **Şekillendirme:** progresif kalıp (İzmir Kalıp, Array kalıphanesi) **veya** rollform + kesme (YCS Metal Form – hassasiyet doğrulanmalı). 160–400 ton servo/mekanik pres.
3. **Yuvarlanma yolu işlemi:** indüksiyon sertleştirme veya karbonitrürasyon (Dosan Isıl İşlem; doğrulanmalı).
4. **Kaplama:** elektro Zn veya ZnNi + pasivasyon (Kromsan, İzmir Galvaniz – Cr(VI)-free, RoHS uyumlu olmalı).
5. **Bilya kafesi:** POM enjeksiyon (küçük kalıp ~3–8 k USD tahmin).
6. **Montaj:** perçin/punta, bilya dolumu, kilit montajı – yarı otomatik fikstür.
7. **Test:** kayma kuvveti, statik yük (2× nominal), çevrim testi (ör. 20.000), tuz sisi (ISO 9227 NSS, 48–96 saat – müşteri spesifikasyonuna göre).

**Prototip seti için minimum:** yumuşak kalıp/lazer kesim + abkant prototipleri, 20–50 set, bağımsız laboratuvar testi (TSE, TÜV SÜD/TÜRKAK akrediteli lab). Tahmini bütçe **15.000–35.000 USD**.

## 7. İş modelleri karşılaştırması (P2 örneği, Excel “Is_Modelleri”)

| Model | Başlangıç | İşletme sermayesi | Kalıp | MOQ | Nakit döngüsü | Brüt marj | Başabaş (tahmin) | Ana risk |
|---|---|---|---|---|---|---|---|---|
| 1. Private label | 8k | 15k | 0 | 500 | ~90 gün | ~%28 | ~2 ay* | Farklılaşma yok, Çin ile rekabet |
| 2. Ortak geliştirme | 25k | 30k | 0 (üretici) | 1.000 | ~100 gün | ~%38 | ~3 ay* | IP paylaşımı, taahhüt |
| 3. Fason (müşteri çizimi) | 15k | 40k | 20k | 2.000 | ~110 gün | ~%34 | ~3 ay* | Çizim gerekli |
| 4. Fason + kendi kalıbı | 60k | 60k | 160k | 3.000 | ~120 gün | ~%44 | ~7 ay* | Kalıp batık maliyet |
| 5. Kendi fabrikası | 1,5 M | 400k | 160k | 5.000 | ~150 gün | ~%55 | ~19 ay* | Capex, onay süresi |

\* Başabaş, **satışlar başladıktan sonra** ve tabloda varsayılan aylık hacim (800–4.000 set) satılırsa geçerlidir. İlk satışa kadar geçen **6–12 aylık onay süresi dahil değildir.**

## 8. Karar
- **P1'e (standart ray) ihracat amaçlı girmeyin.** Yalnız yurt içi kabin üreticilerine ikame olarak, mevcut mobilya ray üreticisinin kalıbıyla düşünülebilir.
- **P2 (ağır GPU rayı) = ana ray fırsatı**, model 2 (ortak geliştirme) ile başlayıp hacim doğrulanınca model 4'e geçin.
- **P3** için bugün yalnızca patent/FTO ve müşteri keşfi yapın; üretim yatırımı yapmayın.
- Ray işi tek başına riskli olduğundan, **sıvı soğutma paslanmaz fabrikasyonu (drip tray, manifold, CDU alt montajı)** ile paralel portföy önerilir (bkz. ana rapor, puanlama).
