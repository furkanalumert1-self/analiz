# Nihai Karar Raporu

Tarih: 2026-11-30 · Dayanak: 126 global ürün, 392 Reddit gönderisi, 120 G2 yorumu, Türkiye rekabet taraması, 20 fırsatın ağırlıklı puanlaması. Tüm fırsatların kanıt güveni **orta veya düşük**; hiçbiri Türkiye'de müşteri görüşmesiyle doğrulanmadı.

## 10 sorunun cevabı

| # | Soru | Cevap | Kısa gerekçe |
|---|---|---|---|
| 1 | Türkiye'deki en büyük 5 fırsat | **KayıtGüvence (81), HatNabzı (77), CXGözlem (77), SIPKopilot (77), AjanSınav (75)** | Ağırlıklı puan; dördünde Türkiye'de doğrudan rakip tespit edilemedi, HatNabzı'nda yalnızca pahalı yabancı ürünler var |
| 2 | En önemli problemi çözen | **KayıtGüvence** | Eksik kayıt = uyum/denetim riski; global büyük üreticiler (Verint, NICE) bu sorun için ayrı ürün satıyor |
| 3 | Rekabeti en düşük | **KayıtGüvence** (çok üreticili, bağımsız) | Var olan çözümler kendi kayıt sistemlerine bağlı; bağımsız ürün ne TR'de ne globalde yaygın (Kerv hariç) |
| 4 | Müşteri bulması en kolay | **HatNabzı** | Hedef: 444/0850 hattı olan herkes; numaralar herkese açık; değer, müşterinin kendi numarasıyla entegrasyonsuz gösterilebilir |
| 5 | En hızlı geliştirilebilen | **SIPKopilot** (3 hafta), ardından HatNabzı (3–4 hafta) | Pcap ayrıştırma + kural motoru; dış entegrasyon yok |
| 6 | Abonelik potansiyeli en yüksek | **KayıtGüvence** ve **HatNabzı** | Sürekli izleme doğası gereği aylık; KayıtGüvence'de ARPA yüksek (600–1.500 $), HatNabzı'nda kullanım her gün |
| 7 | Teknik deneyimle en uyumlu | **KayıtGüvence** | Verint/Avaya/Genesys + çağrı kayıt + SQL Server + RTP + incident yönetimi birebir örtüşüyor |
| 8 | Türkiye'den globale açılabilen | **SIPKopilot** | Dil/regülasyon bağımsız, self-servis, global VoIP/MSP ve voice AI telefon ekipleri hedef |
| 9 | 30 günde ücretli müşteri potansiyeli | **HatNabzı** (ve küçük tutarlı SIPKopilot) | Güvenlik incelemesi yok; 7 günlük ücretsiz rapor → ücretli plana geçiş; tutar küçük olduğu için tek imzayla alınabilir |
| 10 | Tek ürün seçilecek olsa | **"Contact Center Güvence Platformu": HatNabzı ile başla, KayıtGüvence'ye genişle** | Aşağıda |

## Tek ürün önerisi: Güvence Platformu (HatNabzı → KayıtGüvence)

İki ürün aynı soruyu cevaplar: *"Olması gereken oldu mu?"* (Hat cevap verdi mi? Çağrı kaydedildi mi?) Aynı alıcı (CC teknoloji/operasyon müdürü), aynı satış hikâyesi, aynı panel ve uyarı altyapısı.
- **0–30 gün:** HatNabzı MVP; 20 hedef şirketin 444 hattı için izinli ücretsiz 7 günlük rapor; ilk 2–3 ücretli müşteri.
- **30–90 gün:** Aynı müşterilere KayıtGüvence pilotu (on-prem ajan). Yüksek ARPA burada.
- **90+ gün:** CXGözlem modülü (Genesys Cloud) ve global satış için SIPKopilot'u ayrı, self-servis ürün olarak yayınlama değerlendirilir.

**Karşıt kanıtlar / belirsizlikler:** HatNabzı'nda dakika maliyeti marjı düşürebilir ve global rakipler (Cyara/Spearline) büyük kurumlarda zaten olabilir; KayıtGüvence'de banka satış döngüsü uzun ve sorunun TR'deki sıklığı doğrulanmadı.
**Doğrulanacak varsayımlar:** (1) 20 hedef firmadan en az 5'i ücretsiz hat raporunu kabul eder; (2) en az 2'si 149–449 $/ay öder; (3) pilot yapılan kayıt sistemlerinde ölçülebilir kayıt kaybı (>%0,5) bulunur; (4) otomatik test çağrısı operatör koşullarına uygundur.

---

## Üç ayrı öneri

### A) En hızlı gelir: **HatNabzı**
- **Gerekçe:** Entegrasyon ve veri erişimi gerektirmez; demo, müşterinin kendi numarası üzerinde yapılır; satın alma kararı operasyon müdürü düzeyinde; 3–4 haftada MVP.
- **Karşıt kanıt:** Global oyuncular (Cyara, Spearline, Klearcom) var ve kurumsal müşterilerde kullanılıyor olabilir; çağrı başı maliyet; düşük ARPA'da 40+ müşteri gerekir.
- **Belirsizlik:** Türk kurumlarının bu hizmete bütçe ayırma isteği; test çağrılarının hukuki ve operatör koşulları açısından uygunluğu.
- **Doğrulama:** İlk 30 günde 20 ücretsiz rapor teklifi → ≥5 kabul → ≥2 ödeme.

### B) En düşük rekabetli niş: **KayıtGüvence**
- **Gerekçe:** Türkiye'de bağımsız, çok üreticili kayıt denetim ürünü tespit edilemedi; global örnekler (Verint Capture Verification, Kerv CDR Assure, NICE, Uniphore) problemin para ödenen bir problem olduğunu gösteriyor; girişimcinin geçmişi ile en güçlü "hak edilmiş avantaj".
- **Karşıt kanıt:** Büyük kurumlar Verint/NICE'ın kendi doğrulama modüllerini alabilir; TR'de problemi açıkça dile getiren kaynak bulunamadı.
- **Belirsizlik:** Banka güvenlik süreçleri (BDDK yurt içi sistem şartı → on-prem), üretici şemalarına erişim.
- **Doğrulama:** 5 CC teknoloji yöneticisiyle problem görüşmesi; 1 pilotta gerçek kayıt kaybı oranı ölçümü.

### C) Uzun vadede en yüksek ölçek: **SIPKopilot**
- **Gerekçe:** Dil ve regülasyon bağımsız; global VoIP sağlayıcıları, MSP'ler ve hızla büyüyen voice AI şirketlerinin telefon katmanı (Retell'in PCAP analiz edebilen mühendis araması bunun sinyali) hedef; self-servis büyüme; AI gerçek bir zor işi (yorumlama) çözüyor, "ürüne ChatGPT eklemek" değil — teşhis deterministik kurallarla yapılır.
- **Karşıt kanıt:** Açık kaynak alışkanlığı (Homer, sngrep, VoIPmonitor) ödeme isteğini düşürebilir; düşük ARPA → 60–160 müşteri gerekir; voice AI platformları kendi hata ayıklama araçlarını geliştirebilir.
- **Belirsizlik:** Self-servis dönüşüm oranı; büyük oyuncuların (Twilio Voice Insights, Telnyx) benzer özellikleri eklemesi.
- **Doğrulama:** Ücretsiz katmanla 60 günde ≥300 kayıt, ≥%3 ücretli dönüşüm.

## Alternatif olarak değerlendirilen ama önerilmeyenler
- **AjanSınav (75):** Global olarak iyi fonlanmış rakipler (Coval 28 M$, Hamming, Cekura) ve Türkiye voice AI pazarının erken olması nedeniyle ikinci dalgaya bırakıldı; Türkçe/Bölge dilleri farklılaşması güçlüyse yeniden değerlendirilmeli.
- **Türkçe Auto-QA ve SesKalkan:** Yerli güçlü oyuncu (SESTEK) ve yüksek ML yatırımı nedeniyle düşük öncelik.
