# Fiyatlandırma ve Gelir Simülasyonu

Tüm fiyatlar **öneridir**; müşteri görüşmeleriyle doğrulanmamıştır. Global referans fiyatlar kaynaklıdır (Cekura 30 $/koltuk + 0,25 $/test dk; Dubber 14,95–29,95 $/kullanıcı; Klearcom AWS 12 ay 90.000 $; Observe.AI modülü ~69 $/ajan/ay; Operata 3.000'den başlıyor). KDV hariç.

## Net gelir formülü

`Net = Müşteri sayısı × ARPA × (1 − değişken maliyet oranı) − sabit aylık gider`

Sabit gider kalemleri: altyapı, araçlar (Apollo/LinkedIn Sales Navigator, e-posta), muhasebe/hukuk, yarı zamanlı destek, bakım. Gelir vergisi/kurumlar vergisi **dahil değildir**; net hedef vergi öncesi faaliyet kârıdır. Hedef: **10.000 $/ay net**.

Gerekli müşteri = (10.000 + sabit gider) / (ARPA × (1 − değişken oran)), yukarı yuvarlanır.

## 1. KayıtGüvence

| Plan | Türkiye | Global |
|---|---|---|
| Starter (≤150 koltuk) | 450 $/ay | 900 $/ay |
| Growth (≤600 koltuk) | Koltuk başı 2,5 $ (min 900 $/ay) | Koltuk başı 4 $ |
| Enterprise (on-prem, SSO, çok site) | 2.500 $+/ay | 5.000 $+/ay |
| Kurulum (tek seferlik) | 1.500–3.000 $ | 3.000–6.000 $ |
| White-label (entegratör/BPO) | Liste fiyatından %30 indirim | — |

Sabit gider 2.500 $/ay (satış öncesi güvenlik dokümantasyonu, destek dahil), değişken %10.

| Senaryo | ARPA | Gerekli müşteri | Brüt aylık ciro |
|---|---:|---:|---:|
| Muhafazakâr | 600 $ | 24 | 14.400 $ |
| Normal | 900 $ | 16 | 14.400 $ |
| İyimser | 1.500 $ | 10 | 15.000 $ |

## 2. HatNabzı

| Plan | Türkiye | Global |
|---|---|---|
| Starter: 3 numara, 15 dk aralık | 149 $/ay | 249 $/ay |
| Growth: 10 numara, 5 dk, 5 IVR senaryosu | 449 $/ay | 799 $/ay |
| Enterprise: sınırsız senaryo, çok operatörlü test, SLA raporu | 1.200 $+/ay | 2.500 $+/ay |
| Kullanım bazlı: ek test çağrısı | 0,05 $/çağrı | 0,08 $/çağrı |

Sabit gider 2.000 $/ay, değişken %25 (dakika + STT).

| Senaryo | ARPA | Gerekli müşteri | Brüt aylık ciro |
|---|---:|---:|---:|
| Muhafazakâr | 250 $ | 64 | 16.000 $ |
| Normal | 400 $ | 40 | 16.000 $ |
| İyimser | 700 $ | 23 | 16.100 $ |

## 3. CXGözlem

| Plan | Türkiye | Global |
|---|---|---|
| Starter (≤100 ajan) | 500 $/ay | 900 $/ay |
| Growth | Ajan başı 4 $ | Ajan başı 6 $ |
| Enterprise (masaüstü ajanı, ITSM, SSO) | 2.000 $+/ay | 4.000 $+/ay |
| Kurulum | 1.000 $ | 2.000 $ |

Sabit gider 2.500 $/ay, değişken %12.

| Senaryo | ARPA | Gerekli müşteri | Brüt aylık ciro |
|---|---:|---:|---:|
| Muhafazakâr | 700 $ | 21 | 14.700 $ |
| Normal | 1.200 $ | 12 | 14.400 $ |
| İyimser | 2.000 $ | 8 | 16.000 $ |

## 4. SIPKopilot

| Plan | Fiyat (global tek fiyat) |
|---|---|
| Ücretsiz | Ayda 5 pcap, 10 MB |
| Bireysel | 49 $/ay |
| Ekip (5 kullanıcı) | 299 $/ay |
| Sağlayıcı (HEP akışı, API, white-label rapor) | 999 $/ay |

Sabit gider 1.500 $/ay, değişken %20 (LLM + depolama).

| Senaryo | ARPA | Gerekli müşteri | Brüt aylık ciro |
|---|---:|---:|---:|
| Muhafazakâr | 90 $ | 160 | 14.400 $ |
| Normal | 150 $ | 96 | 14.400 $ |
| İyimser | 250 $ | 58 | 14.500 $ |

## 5. AjanSınav

| Plan | Türkiye | Global |
|---|---|---|
| Startup | 199 $/ay + 0,20 $/test dk | 299 $/ay + 0,25 $/test dk |
| Growth | 799 $/ay (2.000 test dk dahil) | 1.199 $/ay |
| Enterprise (üretim izleme, on-prem) | 2.500 $+/ay | Teklif |

Sabit gider 2.000 $/ay, değişken %35.

| Senaryo | ARPA | Gerekli müşteri | Brüt aylık ciro |
|---|---:|---:|---:|
| Muhafazakâr | 250 $ | 74 | 18.500 $ |
| Normal | 450 $ | 42 | 18.900 $ |
| İyimser | 800 $ | 24 | 19.200 $ |

## Yorum
- **En az müşteriyle hedefe ulaşan:** CXGözlem ve KayıtGüvence (10–24 müşteri), ancak satış döngüleri uzun.
- **En çok müşteri gerektiren:** SIPKopilot (58–160) → global self-servis kanal şart.
- Türkiye fiyatları TL kur riskine karşı USD/EUR endeksli sözleşmelerle verilmelidir.
- Bu tablolar dashboard'daki **Gelir Simülasyonu** sayfasında değiştirilebilir parametrelerle yeniden hesaplanabilir.
