# Teknik RFQ Otomasyonu — Ermaksan Senaryosu B

> **Simülasyon.** Bu belgedeki RFQ e-postaları, müşteri adları ve çıktılar örnek amaçlı hazırlanmıştır. Gerçek bir Ermaksan talebi veya gerçek bir yurt dışı müşteri yazışması değildir. Çıktılar, önerilen sistemin nasıl çalışacağını gösteren tasarım örneğidir; çalışan bir canlı entegrasyon değildir.

## 1. Amaç
Yurt dışından İngilizce (veya Almanca, Lehçe vb.) gelen teknik fiyat taleplerinin:
1. Okunup yapılandırılmış teknik veriye dönüştürülmesi,
2. Teklif hazırlamak için eksik olan parametrelerin otomatik listelenmesi,
3. Müşteriye eksik bilgileri soran cevap taslağının hazırlanması,
4. Teknik ekibe ve satışa yönlendirilmesi,
5. Teklif gönderildikten sonra takip hatırlatmalarının oluşturulması.

**Yapay zekâ karar vermez.** Üretilebilirlik, teknik uygunluk, malzeme alternatifi, maliyet, satış fiyatı, teslim tarihi ve kalite garantisi kararları yalnızca Ermaksan'ın yetkili mühendisleri ve satış ekibi tarafından verilir. Sistem bu alanlarda yalnızca "doğrulanması gereken" uyarısı üretir.

## 2. Durum akışı
`Yeni RFQ → Yapay zekâ analizi → Eksik bilgiler → Müşteri cevap taslağı → Teknik ekip incelemesi → Fiyatlandırma → Satış onayı → Teklif → Takip`

| Adım | Kim yapar | Çıktı | İnsan onayı |
|---|---|---|---|
| Yeni RFQ | Gelen kutusu (info@ / satış@) | Kayıt no. (ör. RFQ-2026-014) | — |
| Yapay zekâ analizi | Callypso | Çıkarılan parametre tablosu + güven seviyesi | — |
| Eksik bilgiler | Callypso (kural listesi + LLM) | Eksik / belirsiz / çelişkili alanlar | Satış temsilcisi kontrol eder |
| Müşteri cevap taslağı | Callypso | İngilizce e-posta taslağı | **Zorunlu** — gönderim satış temsilcisinin onayıyla |
| Teknik ekip incelemesi | Ermaksan mühendisi | Üretilebilirlik / tezgâh / ısıl işlem notu | **Zorunlu** |
| Fiyatlandırma | Ermaksan satış + maliyet | Fiyat, termin | **Zorunlu** — yapay zekâ fiyat üretmez |
| Satış onayı | Satış müdürü | Onaylı teklif | **Zorunlu** |
| Teklif | Satış temsilcisi | Teklif PDF'i (Ermaksan şablonu) | — |
| Takip | Callypso hatırlatma | 5/10/20 gün takip taslakları | **Zorunlu** — her takip e-postası onayla gider |

## 3. Örnek RFQ 1 — Özel helis dişli (PDF'de kullanılan örnek)

```
Subject: RFQ – Custom Helical Gear Manufacturing

Hello,

We are looking for a supplier for custom helical gears used in our industrial machinery.

Initial requirements:
- Gear type: Helical gear
- Module: 5 mm
- Number of teeth: 42
- Material: 18CrNiMo7-6
- Quantity: 100 units
- Application: Industrial transmission system
- Requested delivery: 8 weeks
- Technical drawing: To be provided

Could you please confirm your manufacturing capability, estimated lead time and quotation requirements?

Best regards.
```

### 3.1 Çıkarılan bilgiler
| Alan | Değer | Kaynak ifade | Durum |
|---|---|---|---|
| Ürün tipi | Helis dişli | "Gear type: Helical gear" | Net |
| Modül | 5 mm | "Module: 5 mm" | **Belirsiz** — normal (mn) mi alın (mt) modülü mü belirtilmemiş |
| Diş sayısı | 42 | "Number of teeth: 42" | Net |
| Malzeme | 18CrNiMo7-6 (EN 10084, sementasyon çeliği) | "Material: 18CrNiMo7-6" | Net |
| Miktar | 100 adet | "Quantity: 100 units" | Net — tek parti mi, çağrılı sipariş mi belirsiz |
| Kullanım alanı | Endüstriyel güç aktarım sistemi | "Application: Industrial transmission system" | Genel — tork/devir yok |
| İstenen teslim süresi | 8 hafta | "Requested delivery: 8 weeks" | Net — sipariş tarihinden mi, çizim onayından mı belirsiz |
| Teknik çizim | Yok (sonra gönderilecek) | "To be provided" | **Eksik** |

### 3.2 Eksik veya doğrulanması gereken bilgiler
| # | Parametre | Neden gerekli | Öncelik |
|---|---|---|---|
| 1 | Teknik çizim + revizyon numarası | Tüm ölçü ve toleransların tek kaynağı | Kritik |
| 2 | Normal / alın modülü | Helis dişlide çap hesabını değiştirir | Kritik |
| 3 | Helis açısı ve yönü (sağ/sol) | Kesici ve kurulum seçimi | Kritik |
| 4 | Basınç açısı (ör. 20°) | Takım seçimi | Kritik |
| 5 | Diş genişliği | Malzeme ve işleme süresi | Kritik |
| 6 | Profil kaydırma, dış çap, göbek/delik ölçüleri, kama/kanal | Parça geometrisi | Kritik |
| 7 | Tolerans/kalite sınıfı (ISO 1328 / DIN 3961-3962) | Taşlama gerekip gerekmediği | Yüksek |
| 8 | Isıl işlem (sementasyon, sertleştirme derinliği CHD) | Süreç planı | Yüksek |
| 9 | Yüzey sertliği (ör. 58–62 HRC) ve çekirdek sertliği | Kalite kontrol kriteri | Yüksek |
| 10 | Yüzey pürüzlülüğü (Ra) diş yanağı | Taşlama / honlama ihtiyacı | Orta |
| 11 | Test ve sertifika (EN 10204 3.1, ölçüm raporu, ultrasonik/manyetik parçacık) | Dokümantasyon maliyeti | Orta |
| 12 | Eş dişli bilgisi (çalışma mesafesi, pinyon) | Uyumluluk | Orta |
| 13 | Teslim şekli (Incoterms), varış yeri, ambalaj | Lojistik | Orta |
| 14 | Yıllık tahmini ihtiyaç / tekrar siparişi | Fiyat ve planlama | Düşük |

Sistem bu tabloyu kural tabanlı bir kontrol listesiyle (dişli tipi → zorunlu parametreler) üretir; LLM yalnızca serbest metinden değer çıkarır. Böylece "eksik" kararı tahmine değil, Ermaksan'ın onaylayacağı listeye dayanır.

### 3.3 Müşteri cevap taslağı (İngilizce — TASLAK, gönderilmedi)
```
Subject: RE: RFQ – Custom Helical Gear Manufacturing

Dear [Name],

Thank you for your enquiry regarding 100 custom helical gears (m5, z=42, 18CrNiMo7-6).

To allow our engineering team to review manufacturability and prepare an accurate quotation, could you please share:

1. The technical drawing with revision number
2. Whether 5 mm is the normal or transverse module
3. Helix angle and hand, pressure angle and face width
4. Required accuracy grade (ISO 1328 or DIN 3962)
5. Heat treatment, case depth and surface/core hardness requirements
6. Required inspection documents or certificates (e.g. EN 10204 3.1)
7. Delivery terms (Incoterms) and destination

Once we receive these details, our engineering team will review the request and we will come back to you with lead time and quotation.

Kind regards,
[Sales representative]
Ermaksan Makina Dişli
```
Taslak, termin veya fiyat taahhüdü içermez; "8 hafta" talebine mühendislik incelemesi öncesinde yanıt verilmez.

### 3.4 Teknik ekip inceleme kartı (sistemin hazırladığı özet)
- Talep: 100 × helis dişli, m5 (tip belirsiz), z42, 18CrNiMo7-6
- Eksik kritik bilgi: 6 (çizim, modül tipi, helis açısı, basınç açısı, diş genişliği, geometri)
- Mühendis kararı bekleyen alanlar: üretilebilirlik, tezgâh/taşlama planı, ısıl işlem tedarikçisi, termin
- Satış kararı bekleyen alanlar: fiyat, ödeme ve teslim şartları
- Not: Müşteri ülkesi/şirketi CRM'de yok → yeni müşteri kaydı önerisi

## 4. Örnek RFQ 2 — Twinshaft beton mikser redüktörü (web demosunda ikinci sekme)
```
Subject: Enquiry – Replacement gearbox for twin-shaft concrete mixer

Hello,

We operate a 3 m³ twin-shaft concrete mixer at one of our batching plants and are looking for a replacement gearbox / an alternative supplier.

- Mixer: twin shaft, 3 m³ compacted concrete output
- Motor: 2 × 55 kW, 1480 rpm
- Existing gearbox: [brand/model on nameplate]
- Quantity: 2 units (1 + 1 spare)
- Delivery: Poland, as soon as possible

Can you offer a compatible gearbox? Please send price and lead time.

Regards,
```
**Çıkarılan:** Ürün = twinshaft mikser redüktörü; uygulama = beton santrali; mikser hacmi = 3 m³; motor = 2 × 55 kW, 1480 d/d; miktar = 2; teslim = Polonya.
**Eksik / doğrulanacak:** mevcut redüktör marka-model ve etiket fotoğrafı; çıkış devri ve tork; mil çıkış ölçüleri ve bağlantı flanşı; montaj pozisyonu; senkronizasyon (iki redüktör arası bağlantı) tipi; yağlama/soğutma; çalışma süresi (saat/gün); ortam sıcaklığı; Incoterms. **Uyarı:** "uyumlu redüktör" ifadesi mühendis teyidi olmadan kullanılmaz; muadil ürün önerisi yalnızca teknik ekip kararıyla.

## 5. Güvenlik ve veri
- Müşteri teknik çizimleri, Ermaksan'ın yazılı izni olmadan harici bir servise gönderilmez. Pilot için iki seçenek: (a) yalnızca e-posta gövdesi işlenir, ekler işlenmez; (b) veri işleme sözleşmesi (DPA) ve AB/TR veri yerleşimi olan, verileri model eğitiminde kullanmayan bir LLM API'si ile ekler işlenir.
- Erişim: yalnızca Ermaksan satış e-posta kutusuna okuma izni; gönderim yetkisi yok (taslak kutusuna yazar).
- Saklama: çıkarılan veriler ve ekler Ermaksan'ın belirlediği süre (öneri: 24 ay) tutulur, talep üzerine silinir.
- Her taslak ve karar kim tarafından onaylandığıyla birlikte kayıt altına alınır.

## 6. Ölçülecek metrikler (pilotta)
- İşlenen RFQ sayısı
- RFQ başına ilk yanıt süresi (talep → eksik bilgi e-postası)
- Ön hazırlık süresi (talep → mühendise giden özet)
- Mühendisin düzeltmek zorunda kaldığı çıkarım oranı (doğruluk)
- Eksik bilgi nedeniyle bekleyen RFQ sayısı
