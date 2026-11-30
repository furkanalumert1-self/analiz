# Teklif Sonrası Takip — Ermaksan Senaryosu C

> **Simülasyon.** Aşağıdaki teklif numaraları, müşteri adları, tarihler ve durumlar örnek verilerdir. Gerçek Ermaksan teklifleri veya müşterileri değildir. Müşteri adları kurgusaldır ve gerçek şirketleri temsil etmez.

## 1. Amaç
Gönderilmiş ancak yanıt alınamamış tekliflerin görünür kalması; hangi teklifin hangi gün, kim tarafından, hangi mesajla takip edileceğinin satış ekibine önerilmesi. Sistem **hatırlatır ve taslak hazırlar; göndermez.** Her takip e-postası satış temsilcisinin onayıyla gider.

## 2. Durumlar
| Kod | Durum | Sistem davranışı |
|---|---|---|
| S1 | Yeni teklif talebi | RFQ analizi başlar (bkz. teknik-rfq-otomasyonu.md) |
| S2 | Eksik teknik bilgi bekleniyor | Müşteriye soru taslağı; 5 gün yanıt yoksa hatırlatma |
| S3 | Teknik incelemede | Mühendise atanır; SLA aşımında satış uyarılır |
| S4 | Fiyatlandırma aşamasında | Satış/maliyet ekibine görev |
| S5 | Teklif gönderildi | Takip tarihi otomatik önerilir |
| S6 | Müşteri yanıtı bekleniyor | Takip zamanı yaklaşınca taslak hazırlanır |
| S7 | Takip zamanı geldi | Panelde kırmızı; taslak onaya düşer |
| S8 | Revize teklif isteniyor | Teknik/fiyat değişikliği görevi açılır |
| S9 | Kazanıldı | Rapora işlenir; tekrar sipariş hatırlatması önerilir |
| S10 | Kaybedildi | Kayıp nedeni sorulur (fiyat / termin / teknik / rakip / iptal) |

## 3. Örnek takip ekranı (simülasyon)
| Müşteri (kurgusal) | Ülke | Ürün | Teklif no | Teklif tarihi | Son iletişim | Sonraki takip | Durum | Sorumlu | Önerilen aksiyon |
|---|---|---|---|---|---|---|---|---|---|
| Örnek Mischtechnik GmbH | Almanya | Twinshaft redüktör (2 adet) | TKL-2026-118 | 03.11.2026 | 03.11.2026 | 13.11.2026 | Takip zamanı geldi | Satış Temsilcisi A | 10. gün takip taslağını onayla |
| Örnek Agro Sp. z o.o. | Polonya | Yem karma redüktörü 702 tip (40 adet) | TKL-2026-121 | 10.11.2026 | 14.11.2026 | 20.11.2026 | Müşteri yanıtı bekleniyor | Satış Temsilcisi B | Teknik soruya verilen yanıtı teyit et |
| Örnek Conveyor Ltd | Birleşik Krallık | Konveyör bant redüktörü (6 adet) | TKL-2026-124 | 12.11.2026 | 17.11.2026 | — | Revize teklif isteniyor | Satış Temsilcisi A | Termin revizyonu için üretim planlamaya sor |
| Örnek Gear Service BV | Hollanda | Özel helis dişli (100 adet) | RFQ-2026-014 | — | 18.11.2026 | 23.11.2026 | Eksik teknik bilgi bekleniyor | Satış Temsilcisi B | Çizim ve modül tipi için hatırlatma |
| Örnek Mining s.r.o. | Çekya | Ağır hizmet tipi redüktör revizyonu | TKL-2026-109 | 21.10.2026 | 31.10.2026 | 20.11.2026 | Takip zamanı geldi | Satış Temsilcisi A | 20. gün son takip — karar zamanı sor |
| Örnek Batching SRL | Romanya | Panmikser redüktörü (3 adet) | TKL-2026-102 | 07.10.2026 | 28.10.2026 | — | Kazanıldı | Satış Temsilcisi B | Teslimat sonrası memnuniyet + tekrar sipariş notu |

## 4. 5 / 10 / 20 gün takip mantığı (öneri — süreler satış ekibince belirlenir)
- **5. gün:** Teklifin ulaştığını teyit, teknik soru olup olmadığını sor. Kısa, bilgi odaklı.
- **10. gün:** Karar sürecini ve zaman çizelgesini sor; gerekiyorsa teknik görüşme (Teams) öner.
- **20. gün:** Nazik kapanış — "projeniz ertelendiyse ne zaman tekrar yazalım?" Yanıt yoksa durum "Müşteri yanıtı bekleniyor → Pasif" olarak işaretlenir, 60 gün sonra yeniden hatırlatma.

Endüstriyel redüktör ve özel dişli alımlarında karar döngüsü haftalar-aylar sürebilir; takip sıklığı ürün ve müşteri tipine göre (OEM seri alım / yedek parça / proje) satış ekibi tarafından ayarlanmalıdır.

## 5. İngilizce takip taslakları (TASLAK — gönderilmedi)

**5. gün**
```
Subject: Quotation TKL-2026-118 – twin-shaft mixer gearboxes

Dear [Name],

I wanted to make sure our quotation TKL-2026-118 for two twin-shaft mixer gearboxes reached you.
If any technical point needs clarification, our engineering team is happy to go through it with you.

Kind regards,
[Name] – Ermaksan Makina Dişli
```

**10. gün**
```
Subject: RE: Quotation TKL-2026-118

Dear [Name],

Following up on our quotation from 3 November. Could you share where the project stands and when you expect to decide?
If useful, we can arrange a short call with our engineer to review dimensions and interface details.

Kind regards,
[Name]
```

**20. gün**
```
Subject: RE: Quotation TKL-2026-118

Dear [Name],

I don't want to fill your inbox. If the project has been postponed, just let me know when it would be better to get back to you and I'll make a note.

Kind regards,
[Name]
```

## 6. Kurallar
- Takip e-postaları otomatik gönderilmez; onay kuyruğuna düşer.
- Müşteri "ilgilenmiyoruz" veya "listeden çıkarın" yanıtı verirse tüm takipler durur.
- Teklif tutarları ve fiyatlar yapay zekâ tarafından değiştirilmez.
- Veriler ERP/CRM'deki teklif kaydından okunur (entegrasyon pilotta değerlendirilecek); pilot başlangıcında paylaşılan bir tablo (Excel/Google Sheets) ile çalışılabilir.
