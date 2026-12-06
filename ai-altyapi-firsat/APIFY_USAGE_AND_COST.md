# Apify Kullanımı ve Maliyet Raporu

Tarih: **2026-12-06** · Bütçe tavanı: **20 USD** (aşılmadı; onay gerekmedi)

> **Güvenlik:** API anahtarı yalnızca oturum içindeki geçici bir ortam değişkeni dosyasından (`APIFY_TOKEN`, izin 600) okundu. Anahtar bu depoya, kaynak koda, raporlara veya siteye **yazılmamıştır**. Kullanıcı anahtarı sohbete yapıştırdığı için **Apify Console → Settings → Integrations bölümünden anahtarı yenilemesi (rotate) önerilir.**

## Özet
| Metrik | Değer |
|---|---|
| Toplam çalıştırma | 10 |
| Başarılı | 10 |
| Toplam maliyet (çalıştırma bazlı) | **≈ 0,98 USD** |
| Hesap aylık kullanım (öncesi → sonrası) | 5,24 → 6,29 USD (FREE plan; aynı ay içindeki diğer kullanımlar dahil) |
| Bütçe kullanımı | ~%5 |

## Kullanılan aktörler (doğrulanmış)
| Aktör | Amaç | Fiyatlandırma (çalıştırma anında) |
|---|---|---|
| `apify/google-search-scraper` | Google SERP: King Slide finansal haberleri, rakipler, Türk üreticiler, alıcılar, standartlar, İzmir tedarikçileri (TR/EN/DE/ZH sorgular) | Sonuç sayfası başına ~0,0045 USD (FREE tier) |
| `apify/website-content-crawler` (cheerio) | Türk üretici sitelerinden ürün/iletişim sayfası metni | Hesaplama birimi bazlı |

## Çalıştırma kaydı
| # | Run ID | Aktör | Çıktı | Kayıt | USD |
|---|---|---|---|---|---|
| 1 | YAzxV5Jhxu3B4CAG8 | google-search-scraper | Bileşen kategorileri | 14 sayfa | 0,063 |
| 2 | Iz0vkPW9I3u2C55uM | google-search-scraper | King Slide finans/patent | 14 | 0,063 |
| 3 | Z9HsD3pd7g89WmTBe | google-search-scraper | Küresel rakipler | 25 | 0,104 |
| 4 | 2cOBbMO6HWqyzaBjB | google-search-scraper | Alıcılar (1. tur) | 24 | 0,099 |
| 5 | UJeQRmpFy7rDTqFiQ | google-search-scraper | Türk üreticiler (1. tur) | 28 | 0,126 |
| 6 | fsRmBJvgvQt4YL9Q5 | google-search-scraper | Türk üreticiler (2. tur) | 30 | 0,122 |
| 7 | 6CfONUcAOwJhHRudI | google-search-scraper | Standart, fiyat, patent, Tayvan rakipleri | 23 | 0,099 |
| 8 | KTPWUe66rC1dqZLP9 | google-search-scraper | Alıcılar (2. tur, 10 ülke) | 44 | 0,194 |
| 9 | fYhOKCFmfDtLC0tHo | website-content-crawler | Türk üretici siteleri | 100 sayfa | 0,028 |
| 10 | AcSboVYThYchvb9mq | google-search-scraper | İzmir/Ege tedarikçileri | 20 | 0,086 |
| | | | | **Toplam** | **≈ 0,982** |

## Apify dışı kaynaklar (ücretsiz, kamuya açık API/sayfalar)
- **UN Comtrade public preview API** – 11 HS6 kodu × 10 ithalatçı ülke × 2024–2025; Türkiye ihracatı 2024.
- **TWSE OpenAPI** (King Slide gelir tablosu ve aylık gelir), **TPEx OpenAPI** (Nan Juen, Fositek).
- **US CBP CROSS** bağlayıcı tarife kararları (N307172, N302029, N303516, N179035).
- **Google Patents** sorgu uç noktası (sayım ve örnek patentler).
- Firma sitelerinin iletişim/hakkımızda sayfaları (doğrudan HTTP, robots/erişim kısıtlamaları aşılmadan).

## Uyum notları
- Erişim kısıtlamaları (giriş duvarı, CAPTCHA, robots engeli) **aşılmaya çalışılmadı**; erişilemeyen siteler (ör. kingslide.com konteynerden yanıt vermedi) “Doğrulanamadı” olarak işaretlendi veya birincil resmi veriyle (TWSE) ikame edildi.
- Kişisel veri (bireysel e-posta/telefon) toplanmadı; yalnız kurumsal iletişim sayfaları ve genel kurumsal adresler kaydedildi.
- Ham Apify çıktıları depoya eklenmedi (yalnızca işlenmiş, kaynaklı tablolar yayımlandı).
