# 90 Günlük Eylem Planı

Başlangıç: **yarın (T+1)** · Önerilen bütçe çerçevesi: **25.000 USD** (bkz. ana rapor §11)
Strateji: **İki kulvar** – (A) sıvı soğutma paslanmaz fabrikasyonu (drip tray / manifold / CDU braketi) = hızlı nakit ve müşteri öğrenimi; (B) ağır GPU sunucu rayı (P2) = ortak geliştirme ile orta vadeli ana ürün.

---

## Gün 0–30: Doğrulama ve teklif

| # | İş | Çıktı | Sorumlu | Tahmini maliyet |
|---|---|---|---|---|
| 1 | Şirket yapısı (şahıs → Ltd./A.Ş.), ihracat kaydı, banka | Kuruluş | Kurucu | 500–1.500 USD |
| 2 | NDA şablonu (TR/EN) | NDA | Avukat | 300–800 USD |
| 3 | Türk üreticilere ulaşma: **Metray/Metin Akın Metal, İZRAY, İzmir Kalıp, Array, Racksis, Güneş Paslanmaz** + 6 yedek | 12 görüşme, ≥6 RFQ cevabı | Kurucu | Seyahat 800 USD |
| 4 | Tesis ziyaretleri (İzmir/Manisa önce, sonra Kocaeli) | Ziyaret raporları: makine parkı, belge kopyaları | Kurucu | dahil |
| 5 | AB/ABD alıcılarına keşif: `GLOBAL_BUYERS.csv` orta ölçek listesinden 40 firma | ≥8 keşif görüşmesi, ≥3 çizim/ihtiyaç | Kurucu | 0–300 USD (LinkedIn/araçlar) |
| 6 | Bağlayıcı tarife ön çalışması (8302.42 vs 8473.30) | Gümrük müşaviri notu | Müşavir | 200–500 USD |
| 7 | Ön patent taraması (CPC A47B 88/xx, H05K 7/14xx) | Riskli özellik listesi | Kurucu + vekil ön görüşme | 500–1.500 USD |

**Go/No-Go #1 (Gün 30):**
- ✅ GO: ≥2 Türk üretici yazılı teklif verdi **ve** P2 tahmini @10k birim maliyeti ≤ 40 USD **ve** ≥3 alıcı ihtiyaç/çizim paylaştı.
- ⚠️ PİVOT: Ray tarafında teklif yok ama sıvı soğutma kulvarında ≥2 alıcı çizimi var → yalnız A kulvarı.
- ❌ NO-GO: Hiçbir alıcı ihtiyaç doğrulamadı **ve** üretici teklifleri hedefin %30 üzerinde → dur, harcamayı kes (harcanan ≤ 5.000 USD).

## Gün 30–60: Prototip ve test

| # | İş | Çıktı | Tahmini maliyet |
|---|---|---|---|
| 1 | A kulvarı: 2 alıcının çiziminden drip tray / braket prototipleri | 5–10 numune, ölçüm raporu | 2.000–5.000 USD |
| 2 | B kulvarı: P2 tasarım (mevcut teleskopik ray altyapısına göre), DFM | 3D model, çizim | 2.000–4.000 USD (serbest tasarımcı) |
| 3 | P2 yumuşak kalıp/prototip | 20 set | 5.000–10.000 USD |
| 4 | Bağımsız lab testi (statik, çevrim, tuz sisi) | Test raporu | 2.000–5.000 USD |
| 5 | Basınç/sızdırmazlık testi (manifold numunesi) | Test kaydı | 500–1.500 USD |
| 6 | RoHS/REACH beyan dosyası, malzeme sertifikaları | Uyum dosyası | 300 USD |
| 7 | Basit web sitesi + ürün föyleri (sahip olunmayan sertifika yok) | Site | 300–800 USD |

**Go/No-Go #2 (Gün 60):**
- ✅ GO: Numuneler müşteri ölçü/test kriterini geçti **ve** ≥1 alıcı numune değerlendirmeye aldı **ve** P2 statik + çevrim testi geçti.
- ⚠️ DÜZELT: Test başarısız ama kök neden net → 1 iterasyon (+3.000 USD tavan).
- ❌ NO-GO: İki iterasyonda test geçilemedi veya alıcı ilgisi sıfıra indi.

## Gün 60–90: İlk sipariş ve ölçekleme kararı

| # | İş | Çıktı |
|---|---|---|
| 1 | Numunelerin müşteri sahasında değerlendirmesi, geri bildirim döngüsü | Onay/ret yazısı |
| 2 | İlk ticari sipariş (A kulvarı) – küçük parti | PO (satın alma siparişi) |
| 3 | Üretici ile çerçeve sözleşme: fiyat, kalıp mülkiyeti, IP, kalite, gizlilik | İmzalı sözleşme |
| 4 | P2 için 2–3 entegratör/kabin üreticisine numune | Değerlendirme takvimi |
| 5 | FTO vekil görüşü (P2 tasarım dondurulduysa) | Yazılı görüş |
| 6 | Finansman: KOSGEB, İhracat destekleri (Ticaret Bakanlığı pazar araştırması/fuar destekleri), Eximbank kredisi – uygunluk kontrolü | Başvuru listesi |
| 7 | 12 aylık bütçe ve nakit akışı (Excel modeli güncel tekliflerle) | Güncel model |

**Go/No-Go #3 (Gün 90):**
- ✅ ÖLÇEKLE: ≥1 PO alındı (≥5.000 USD) **ve** brüt marj ≥ %25 **ve** üretici teslimatı zamanında → 100k USD aşamasına (fason + kısmi kendi kalıbı) hazırlık.
- ⚠️ SÜRDÜR: PO yok ama ≥2 alıcı resmi numune onay sürecinde → 60 gün uzat, harcamayı sınırla.
- ❌ DUR: PO yok, onay sürecinde alıcı yok → projeyi kapat veya ürün kapsamını değiştir.

## Haftalık KPI'lar
- Ulaşılan alıcı sayısı / yanıt oranı / keşif görüşmesi
- Alınan çizim/RFQ sayısı
- Üretici teklif sayısı, ortalama teklif süresi
- Numune → onay oranı
- Kümülatif harcama vs bütçe
