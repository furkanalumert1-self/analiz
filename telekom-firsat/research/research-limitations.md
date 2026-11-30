# Araştırma Sınırlamaları

1. **Apify bütçesi:** Kullanıcı kararıyla Apify toplam harcaması 2 $ ile sınırlandı; gerçekleşen ≈1,56 $. Planlanan "normal" senaryo (≈9,5 $) uygulanmadı.
   - `trudax/reddit-scraper-lite` arama için Reddit oturum token'ı istedi; çalışmadı (0 $).
   - Reddit için `automation-lab/reddit-scraper` kullanıldı. Senkron API çağrısı ağ geçidinde zaman aşımına uğrayınca betiğin retry mekanizması **aynı işin ikinci kopyasını başlattı**; fark edilip iptal edildi ancak 0,34 $ harcandı. Ders: uzun işler için `run-sync` yerine asenkron başlat + durum sorgula kullanılmalı.
   - `zen-studio/capterra-reviews-scraper` 3 denemede de başarısız oldu (actor exit 1); Capterra yorumları toplanamadı.
   - G2'de Verint için kullanılan ürün adresi sonuç döndürmedi; Verint yorumları toplanamadı.
2. **Örneklem:** G2'den 4 ürün × 30 yorum (en yeni), Reddit'ten 20 sorgu × ~20 gönderi (yorumlar hariç). Niteliksel sinyal olarak kullanıldı; istatistiksel çıkarım yapılmadı. Reddit sonuçlarında konu dışı gönderiler (ör. oyun konsolu, "toll road") vardı; analizde yalnızca ilgili alt forumlar kullanıldı.
3. **Hedef 100 ürün:** 126 ürün kaydı oluşturuldu. Birçok kayıtta kuruluş yılı, fiyat, yatırım ve gelir alanları **"bilinmiyor"**; çünkü kaynaklarda doğrulanamadı. Bazı yatırım bilgileri "doğrulanmadı" notuyla verildi. Ürün listesi web araması, üretici sayfaları ve inceleme siteleri ile oluşturuldu; Crunchbase/LinkedIn şirket sayfaları bütçe nedeniyle taranmadı.
4. **Türkiye rekabet analizi:** "Rakip tespit edilemedi" ifadesi **rakip olmadığı anlamına gelmez**. Yerli entegratörlerin müşteriye özel geliştirdiği araçlar ve kurumların iç çözümleri internetten görünmez. Özellikle KayıtGüvence ve CXGözlem için 5–10 hedef müşteriyle problem doğrulama görüşmesi yapılmalıdır.
5. **Talep doğrulaması:** Türkiye'de hiçbir fırsat için müşteri görüşmesi yapılmadı. Türkiye'ye özgü toll fraud vakası, telekom fatura hatası oranı ve Genesys Cloud müşteri sayısı bulunamadı.
6. **Fiyatlar:** Global fiyatların çoğu kamuya açık değil ("teklif bazlı"). Önerilen fiyatlar karşılaştırmalı tahmindir. Finansal senaryolar varsayımdır; vergi dahil değildir.
7. **Potansiyel müşteriler:** Şirket web siteleri kaynak olarak verildi; "neden potansiyel müşteri" alanı genel kamu bilgisine (büyük çağrı merkezi, 444 hattı vb.) dayanır. Hangi şirketin hangi teknoloji üreticisini (Avaya/Genesys/Verint) kullandığı doğrulanmadı. "(varsayım)" etiketli satırlar özellikle doğrulanmalıdır. Kişi verisi toplanmadı.
8. **Hukuk:** Regülasyon analizi resmi kaynaklara dayanır ancak hukuki görüş değildir; ⚖️ işaretli konular avukatla teyit edilmelidir.
9. **Zaman:** Araştırma tek oturumda (2026-11-30) yapıldı; pazar hızlı değişiyor (özellikle voice AI).
