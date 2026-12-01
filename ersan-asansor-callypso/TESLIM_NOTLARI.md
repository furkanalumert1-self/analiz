# Teslim notları — Ersan Asansör × Callypso (1 Aralık 2026)

## 1. Müşteriye e-posta taslağı (GÖNDERİLMEDİ)

**Konu:** Ersan Asansör için örnek yurt dışı pazar çalışması

Kadir Bey merhaba,

Örnek çalışma teklifimize olumlu dönüşünüz için teşekkür ederim. Konuştuğumuz gibi tek bir ülke ve ürün grubu seçerek küçük bir örnek araştırma hazırladık; PDF ekte.

Web sitenizdeki ürün bilgileri ve kamuya açık ticaret verileri ışığında başlangıç için **Azerbaycan'ı** ve **hastane ile yük asansörlerini** önerdik. Sitenizde Azerbaycan'ın yurt dışı referans ülkeleriniz arasında geçmesi ve iki ürün grubunun teknik tablolarının yayımlanmış olması bu seçimde belirleyici oldu. Çalışmada Azerbaycan'daki asansör satış-montaj firmaları ve yükleniciler arasından 23 aday firmayı kaynaklarıyla listeledik ve bunlardan biri için örnek bir İngilizce ilk temas taslağı hazırladık.

Filtrelenebilir firma listesi ve kaynakların yer aldığı web sürümü:
https://ersan-asansor-callypso.vercel.app/

Çalışmada bazı belge ve referans bilgilerini sizden teyit etmemiz gerektiğini de ayrıca not ettik. Uygun olursanız önümüzdeki günlerde 20 dakikalık kısa bir görüşmede çalışmayı birlikte değerlendirmek isterim; ülke ya da ürün grubu için farklı bir önceliğiniz varsa ona göre de uyarlayabiliriz.

İyi çalışmalar dilerim.

[Ad Soyad]
CallypsoTech
[Telefon]

Ek: Ersan_Asansor_Callypso_Ornek_Calisma.pdf

## 2. Araştırma özeti
- Seçilen pilot: Azerbaycan × hastane (hasta, Sınıf III) ve yük (Sınıf IV) asansörleri; proje bazlı tam sistem tedarik, yerel montaj/servis ortağıyla.
- Firma araştırması: 23 aday; 19'u firmanın kendi web sitesi (veya marka distribütör sayfası) açılarak doğrulandı, 4'ü yalnızca iş dizini kaydı. Yüksek uyum: TS Group, AZPRIDE, EVOLIFT, KİNDEF.
- Örnek temas: TS GROUP MMC (Türkiye dahil çok ülkeden ekipman sattığını belirtiyor).
- Araç: Apify Google Search Scraper (1 çalışma, ~0,04 USD) + firma sitelerinin doğrudan incelenmesi + UN Comtrade API.

## 3. Kaynaklar (erişim 01.12.2026)
Tam liste: https://ersan-asansor-callypso.vercel.app/#kaynaklar
- Ersan: https://ersanasansor.com/hakkimizda/ · https://ersanasansor.com/teknik-ozellikler/ · https://ersanasansor.com/kalite-belgeleri/
- UN Comtrade Azerbaycan ithalatı HS 842810 (2024): https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=31&period=2024&cmdCode=842810&flowCode=M
- Cəbrayıl hastanesi: https://en.apa.az/social/azerbaijan-builds-150-bed-hospital-complex-on-46-hectares-in-jabrayil-photo-506090
- Teknik Düzenleme Kanunu: https://caspianlegalcenter.az/news/more/Regulation-of-technical-safety-of-goods-is-adopted

## 4. Doğrulanamayan / Ersan'dan teyit edilecek noktalar
- Azerbaycan'da asansöre özel güncel teknik düzenleme, AZC/ithalat uygunluk belgesi ve yetkili denetim kurumu (birincil kaynaktan doğrulanamadı).
- Ersan: güncel ISO 9001 (sitede 9001:2000), 2014/33/AB Modül H belgesi (sitede 95/16/EC), EN 81-20/50 uygunluğu, güncel TSE HYB (sitedeki 12.11.2020'de bitiyor).
- Azerbaycan'daki geçmiş projeler (ad, yıl, referans izni); montaj/servis modeli; ihracat kapasitesi ve teklif koşulları.
- Sitede yalnızca sayfa başlığında geçen ürünler: konut, yangın, araç, ağır yük asansörleri; engelli asansörü ve yürüyen merdiven kısmen.
- Firmaların satın alma niyeti veya talebi doğrulanmadı; kişi adı/e-posta derlenmedi.
- Cloudflare korumalı 3 kaynak (azertag.az, report.az, tuvsud.com) otomatik erişimde 403 verdi; tarayıcıda açılır.
