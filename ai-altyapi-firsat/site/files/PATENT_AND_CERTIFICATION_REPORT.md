# Patent, FTO ve Sertifikasyon Raporu

Tarih: **2026-12-06** · Ham patent sorgu çıktıları: `build/patents_raw.json` · Kaynaklar: `SOURCES_AND_EVIDENCE.csv`

> Bu belge hukuki görüş değildir. **Patent ihlali içeren bir üretim stratejisi önerilmez.** Ürün tasarımı dondurulmadan önce hedef pazarlarda (ABD, AB/DE, gerekirse TW/CN) yetkili bir patent vekili ile **serbest kullanım (FTO) analizi** yapılmalıdır.

---

## 1. Patent manzarası (Google Patents sorgusu, 2026-12-06)

Sorgu: `assignee:<firma>` + `(slide rail) (rack OR server)`

| Sahip | Toplam sonuç | Verilmiş (granted) | Not |
|---|---|---|---|
| King Slide Works | **3.154** | **1.403** | US 294 · CN 326 · TW 330 · EP 267 · JP 291 · DE 35 |
| Accuride International | 193 | 151 | |
| Nan Juen International | 117 | 77 | |
| Martas Precision Slide | 73 | 28 | |
| General Devices | 4 | — | |

Konu bazında (King Slide): **tool-less (takımsız montaj) 346**, **kablo yönetim kolu (CMA) 146**, “liquid cooling” + ray **0** (sorgu ifadesine duyarlı; sıvı soğutma ile ilgili tasarımlar “rack”/“tray”/“alignment” terimleriyle dosyalanmış olabilir).

**Okuma notu:** Sonuç sayısı aynı buluşun farklı ülke/yayın kopyalarını içerir; “aile” sayısı daha düşüktür. Şirketin “3.000–3.700+ patent” iddiası bu büyüklükle tutarlıdır.

### Süresi dolmuş örnek patentler (ABD, 20 yıllık süre dolmuş; bakım ücreti/uzatma durumu ayrıca kontrol edilmeli)
| No | Konu (genel) | Başvuru |
|---|---|---|
| US6367899B1 | Ray montaj / kilit | 2001 dolayı |
| US6585335B2 | Ray düzeneği | 2001 dolayı |
| US6375290B1 | Ray düzeneği | 2001 dolayı |
| US6585337B1 | Ray düzeneği | 2001–2002 |
| US7554819B2 | Kablo yönetim kolu (CMA) | 2006-01-19 |
| US7520577B2 | Ray düzeneği | 2006-02-10 |

Süresi dolmuş patentlerdeki **temel** fikirler serbesttir; ancak üzerine geliştirilmiş **yeni** iyileştirmeler (kilit, takımsız braket, yumuşak kapanma, hizalama) hâlâ koruma altında olabilir.

### Güncel başvuru örnekleri (izlenmeli)
US20260266097A1 (slide rail kit), US20260272164A1, US20260215585A1, EP4815650A1.

### Dava ortamı
- King Slide, Wuxi Fanya / Asia Pacific CIS'e karşı Nanjing'de kazandı; tazminat miktarı için temyize gitti (S11, S12).
- Üç Çinli üreticiye daha dava (S13). Nan Juen için de patent riski basında tartışılıyor (S19).
- **Sonuç:** King Slide agresif bir patent savunucusudur; Türk girişimin “King Slide klonu” yapması kabul edilemez risktir.

## 2. En riskli tasarım alanları
1. **Takımsız (tool-less) montaj braketleri** – kare/yuvarlak delik adaptörleri, yaylı pimler.
2. **Ön/arka kilit ve çıkarma (disconnect) mekanizmaları.**
3. **Kablo yönetim kolu bağlantıları.**
4. **Kademeler arası senkronizasyon / yumuşak kapanma.**
5. **Sıvı soğutmalı raflarda hizalama ve kör takma (blind-mate) kılavuzları.**

Düşük riskli alanlar (genel bilgi, yine de kontrol): basit sabit L-ray/raf, damlama tepsisi, manifold braketleri, körleme panelleri, kablo tavaları.

## 3. FTO adımları (önerilen sıra)
1. **Ürün tanımı dondurma:** P2 için yük sınıfı, uzunluk aralığı, montaj tipi (vidalı/takımsız), kilit tipi.
2. **Hedef ülke listesi:** ABD, DE/EP (UPC dahil), NL, UK; ürün oraya ithal edilecekse oranın patentleri önemlidir. TW/CN yalnız orada üretim/satış varsa.
3. **Anahtar kelime + CPC sınıfı araması:** CPC **A47B 88/40–88/49** (çekmece rayları), **H05K 7/14 – 7/1489** (rack montaj/kızak), **A47B 2210/xx**. Google Patents + Espacenet + USPTO PPUBS.
4. **Ana oyuncu portföy taraması:** King Slide, Accuride, Nan Juen, Martas, Jonathan, General Devices, Fositek, Rittal, Schroff/nVent, Dell, HPE, Supermicro (OEM'lerin kendi ray patentleri de vardır).
5. **Bağımsız istem karşılaştırması (claim chart):** her tasarım özelliği için en yakın 20–30 aktif patent.
6. **Etrafından tasarım (design-around):** gerekirse kilit/braket geometrisini değiştir; değişiklik kayıtlarını tut.
7. **Vekil görüşü:** ABD ve EP için yazılı FTO görüşü (tahmini 8.000–25.000 USD; teklif alınmalı).
8. **Kendi buluşlarınızı koruma:** TÜRKPATENT faydalı model (hızlı, ucuz) + PCT.
9. **Sürekli izleme:** yeni yayınlar için aylık alarm (Google Patents/Espacenet RSS).

## 4. Standartlar ve testler

| Standart / gereklilik | Kapsam | Zorunlu mu? | Not |
|---|---|---|---|
| **IEC 62368-1** (EN IEC 62368-1) – Madde 8.11 “Slide-rail mounted equipment (SRME)” | Raya monteli BT ekipmanının ray/braket mekanik dayanımı (uzatılmış konumda aşağı yönlü kuvvet, yanal itme, kilit) | **Ekipman üreticisi için zorunlu** (AB'de LVD kapsamında uyumlaştırılmış standart). Ray tek başına CE işaretlenmez; ancak sunucu üreticisi rayı bu teste sokacağı için **fiilen zorunlu müşteri şartıdır** | Test kuvvet değerleri standardın güncel baskısından (IEC 62368-1:2023) teyit edilmelidir – bu çalışmada metin satın alınmadığı için sayısal değer verilmemiştir |
| **UL 62368-1** | ABD karşılığı | ABD'de sunucu için fiilen zorunlu | |
| **EIA-310-E / ECIA EIA-310** | 19'' rack delik aralığı, U yüksekliği | Fiilen zorunlu (uyumluluk) | S41 |
| **IEC 60297-3-100** | 19'' mekanik boyutlar (Avrupa) | Fiilen zorunlu | |
| **OCP Open Rack V3 (ORv3)** | 21'' OCP rafları, ray/raf arayüzü | İsteğe bağlı (OCP müşterileri için zorunlu) | S34, S35 |
| **IEC 61587-1/-2** | Kabin/şasi mekanik testleri (statik, titreşim) | İsteğe bağlı | Kabin üreticileri kullanır |
| **UL 2416** | BT/AV kabinleri ve rack aksesuarları | İsteğe bağlı (ABD'de sık istenir) | |
| **Telcordia GR-63-CORE (NEBS)** | Deprem, titreşim, yangın – telekom | Yalnız telekom müşterileri | |
| **IEC 60068-2-6 / 2-27 / 2-64** | Titreşim, şok, rastgele titreşim | Müşteri spesifikasyonu | Taşıma testi |
| **ISO 9227 (NSS tuz sisi)** | Kaplama korozyon dayanımı | Müşteri spesifikasyonu (tipik 48–96 saat) | Zn/ZnNi seçimi |
| **EN 15338** | Mobilya uzatma elemanları dayanım/çevrim | Mobilya için; sunucu için referans | TR mobilya ray üreticilerinin “TS EN” raporları buna benzer |
| **RoHS 2011/65/EU + (EU) 2015/863** | Pb, Cd, Hg, Cr(VI), PBB, PBDE, 4 ftalat sınırları | **Zorunlu** (EEE parçası olarak); müşteri beyan ister | Cr(VI) pasivasyon kullanılmamalı |
| **REACH (EC) 1907/2006 Madde 33** | %0,1 üzeri SVHC bildirimi | **Zorunlu** (eşya tedarikçisi) | SCIP veritabanı bildirimi |
| **ISO 9001** | Kalite yönetimi | Fiilen zorunlu (tedarikçi onayı) | |
| **IATF 16949** | Otomotiv kalite | İsteğe bağlı; ODM'ler için güven unsuru | TR otomotiv tedarikçilerinde mevcut |
| **ISO 14001 / ISO 45001** | Çevre / İSG | İsteğe bağlı; büyük müşteri anketlerinde istenir | |
| **Çatışma mineralleri / CMRT, EcoVadis** | Tedarik zinciri uyumu | Büyük OEM'ler için | |
| **Kaynak prosedür onayı (ISO 15614-1, ISO 9606-1; ASME IX)** | Paslanmaz manifold/CDU kaynakları | Sıvı soğutma ürünlerinde müşteri şartı | |
| **PED 2014/68/EU** | Basınçlı ekipman | Genelde düşük basınçlı soğutma devreleri SEP (Madde 4.3) kapsamında kalabilir – ürün bazında değerlendirilmeli | |

### Sunucu rayı için tipik müşteri test paketi (sektör pratiği – müşteri spesifikasyonu ile değiştirilir)
| Test | Amaç | Örnek kriter (tahmini, müşteriye göre) |
|---|---|---|
| Statik yük | Kalıcı deformasyon olmaması | Nominal yükün 1,5–2× (bazı müşterilerde 3×) |
| Uzatılmış konumda sehim | Servis güvenliği | mm cinsinden müşteri limiti |
| Dinamik çevrim | Ömür | 10.000–100.000 çevrim |
| Kayma/açma kuvveti | Kullanılabilirlik | N cinsinden aralık |
| Kilit emniyeti | Düşme önleme | Kilit kuvveti ve tekrarlanabilirlik |
| Titreşim/şok (taşıma) | Raf içinde sevkiyat | IEC 60068 profilleri |
| Tuz sisi | Korozyon | ISO 9227 NSS 48–96 saat |
| Yorulma | Uzun süreli yük | Müşteri protokolü |
| RoHS/REACH beyanı | Uyum | XRF + tedarikçi beyanı |

## 5. Sertifika yol haritası (girişim için)
- **0–90 gün:** Sertifika **iddia edilmez**. Üretici ortağın mevcut ISO 9001/IATF belgeleri (varsa) kopyası alınır, müşteriye “üretici ortağın belgesi” olarak açıkça sunulur.
- **Prototip:** akrediteli laboratuvarda statik/çevrim/tuz sisi raporu (TSE, TÜV SÜD Türkiye, Intertek, SGS – teklif alınmalı).
- **İlk sipariş öncesi:** RoHS/REACH beyan şablonu, malzeme sertifikaları (EN 10204 3.1), PPAP benzeri ilk numune raporu.
- **12 ay:** girişimin kendi ISO 9001'i (dış kaynaklı üretimde de mümkün).
