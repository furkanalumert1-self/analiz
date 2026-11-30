# ROI ve İş Etkisi Analizi

> **Tüm değerler varsayımdır.** Ermaksan'ın gerçek satış, sipariş değeri, RFQ sayısı ve süre verileri bilinmemektedir. Aşağıdaki hesaplar gerçekleşmiş sonuç değildir; web sunumundaki ROI hesaplayıcısında (https://ermaksan-callypso.vercel.app/#pilot) her değer Ermaksan'ın kendi verisiyle değiştirilebilir. Endüstriyel redüktör ve dişli alımlarında satış döngüsü 3–12 ay sürebilir.

## 1. Yeni müşteri kazanımı (aylık kohort)
| Metrik | Temkinli | Orta | İyimser |
|---|---|---|---|
| Araştırılan şirket | 750 | 750 | 750 |
| Uygun bulunan oran | %50 → 375 | %60 → 450 | %70 → 525 |
| Erişilen firma oranı | %90 → 337,5 | %92 → 414 | %95 → 498,8 |
| Yanıt oranı | %3 → 10,1 | %5 → 20,7 | %7 → 34,9 |
| Olumlu yanıt (yanıtların) | %30 → 3,0 | %35 → 7,2 | %40 → 14,0 |
| Nitelikli satış fırsatı (olumluların) | %50 → 1,5 | %55 → 4,0 | %60 → 8,4 |
| Teklif talebi (fırsatların) | %50 → 0,76 | %60 → 2,4 | %65 → 5,4 |
| Satışa dönüşüm (tekliflerin) | %10 → 0,08 | %15 → 0,36 | %20 → 1,09 |
| Ortalama sipariş değeri | €8.000 | €12.000 | €15.000 |
| Sipariş başına brüt kâr | %25 → €2.000 | %28 → €3.360 | %30 → €4.500 |
| **Aylık kohort brüt kârı (6–12 ayda gerçekleşebilir)** | **≈ €150** | **≈ €1.200** | **≈ €4.900** |

Okuma:
- Temkinli senaryoda tek bir aylık kohort, ilk siparişi bile garanti etmez; değer, **tekrar eden** OEM siparişlerinde ve 6–12 aylık birikimde oluşur. Bir yem karma OEM'i yıllık yüzlerce redüktör alabileceği için tek bir kazanılan OEM müşterisinin yıllık değeri tek sipariş değerinin çok üzerinde olabilir (Ermaksan'ın gerçek verisiyle hesaplanmalıdır).
- Pilotun 30 günlük başarı ölçütü bu nedenle satış değil; **nitelikli fırsat ve teklif talebi** olmalıdır.

## 2. Teknik RFQ
| Metrik | Temkinli | Orta | İyimser |
|---|---|---|---|
| Aylık teknik talep | 20 | 40 | 60 |
| Talep başına manuel ön hazırlık | 40 dk | 45 dk | 50 dk |
| Yapay zekâ destekli hazırlık | 10 dk | 8 dk | 6 dk |
| İnsan kontrolü | 10 dk | 8 dk | 6 dk |
| **Aylık zaman tasarrufu** | **6,7 saat** | **19,3 saat** | **38 saat** |
| Saatlik personel maliyeti | €20 | €25 | €30 |
| **Operasyonel maliyet etkisi** | **≈ €133/ay** | **≈ €483/ay** | **≈ €1.140/ay** |
| Takip edilen teklif oranı | %60 → %85 | %60 → %90 | %60 → %95 |

"Ön hazırlık" = talebin okunması, bilgilerin sisteme/tabloya aktarılması, eksiklerin belirlenmesi ve müşteriye soru e-postasının yazılması. Mühendislik değerlendirmesi ve fiyatlandırma süresi bu hesaba **dahil değildir** ve yapay zekâ ile kısalması varsayılmamıştır.

## 3. Pilotta ölçülecekler
- RFQ başına gerçek manuel süre (pilot öncesi 3–5 talep için kronometre)
- Yapay zekâ çıkarımının mühendis tarafından düzeltilme oranı
- Talep → ilk cevap süresi (öncesi / sonrası)
- Takip hatırlatması oluşan ve onaylanan takip sayısı
- Kampanya: teslim edilen, yanıt, olumlu yanıt, nitelikli fırsat

## 4. Uyarılar
- Yanıt oranları ülke, dil, alan adı itibarı ve mesaj kalitesine göre büyük farklılık gösterir; Almanya'da yasal kısıtlar nedeniyle e-posta dışı kanallar gerekebilir.
- Hiçbir senaryo satış veya gelir taahhüdü değildir.
