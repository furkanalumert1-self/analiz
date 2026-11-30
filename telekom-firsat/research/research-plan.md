# Araştırma Planı ve Apify Maliyet Tahmini

Tarih: 2026-11-30 · Durum: **onay bekliyor**

## 0. Ön kontroller (yapıldı)

| Kontrol | Sonuç |
|---|---|
| Apify API erişimi | Çalışıyor (`/v2/users/me` → 200) |
| Apify planı | **FREE** (ikinci hesap), aylık 5 USD kredi |
| Bu dönemin kullanımı | **0,001 USD** (dönem 2026-11-19 → 2026-12-18) — ≈ **5 USD kullanılabilir** |
| Hesap üst limiti | 5 USD/ay (`maxMonthlyUsageUsd`) |
| Repo görünürlüğü | `furkanalumert1-self/analiz` **public** → müşteri listesi, fiyat/maliyet varsayımları git'e girmemeli |

**Sonuç:** Bütçe 5 USD ile sınırlı. "Normal" senaryo (≈9,5 $) sığmaz; **Yalın+ senaryo (≈4,3 $)** uygulanır. Ana keşif kaynağı oturumun kendi web arama/okuma araçlarıdır (Apify maliyeti yok); Apify yalnızca bot korumalı kaynaklarda (G2, Capterra, Reddit) kullanılır.

## 1. Aşamalar

| # | Aşama | Yöntem | Çıktı |
|---|---|---|---|
| 1 | Global ürün keşfi (≥100 ürün, 9 kategori A–I) | Web arama (kategori başına 8–15 sorgu) + resmi site / fiyat / doküman sayfaları okuma | `global-products.json/.csv` |
| 2 | Problem keşfi | Reddit (r/VOIP, r/sysadmin, r/networking, r/callcentres), Hacker News, G2/Capterra yorumları, iş ilanları | `problem-discovery.md` |
| 3 | Türkiye rekabet analizi | TR+EN sorgular; yerli VoIP/çağrı merkezi yazılım firmaları, entegratörler, distribütörler, BTK işletmeci listesi | `turkey-competitors.json` |
| 4 | Ticari doğrulama + puanlama | Prompt'taki 11 kriterli ağırlıklı model, kanıt güven seviyesi | `opportunity-ranking.json`, `top-20-opportunities.md` |
| 5 | Top 5 iş modeli, mimari, fiyat, satış | Analiz + resmi kaynaklar | `top-5-business-models.md`, `technical-architecture.md`, `pricing-strategy.md`, `sales-strategy.md` |
| 6 | Potansiyel müşteriler (ürün başına ~20 TR şirket) | Web arama + şirket siteleri (yalnızca şirket düzeyi veri, kişi verisi yok) | `potential-customers.csv` (**gizli**) |
| 7 | Regülasyon | BTK, KVKK Kurulu, Resmî Gazete, GDPR resmi metinleri | `regulatory-analysis.md` |
| 8 | Dashboard | Next.js + TypeScript, Türkçe, 12 sayfa, filtre/karşılaştırma/hesaplayıcı/CSV-JSON export | `dashboard/` |
| 9 | Nihai rapor + deployment | Vercel (bağlı hesap mevcut) | `final-recommendation.md`, vercel.app linki |

## 2. Apify kullanım planı ve maliyet tahmini

Fiyatlar Apify Store'dan bugün (FREE tier) okunmuştur.

| Actor | Amaç | Hacim (normal) | Birim fiyat | Tahmini |
|---|---|---|---|---|
| `apify/google-search-scraper` | Global + TR keşif, lead arama | ~330 sayfa | 0,0045 $/sayfa | 1,50 $ |
| `zen-studio/g2-reviews-scraper` | Müşteri şikâyetleri | 20 ürün × 25 = 500 | 0,0065 $/yorum | 3,25 $ |
| `zen-studio/capterra-reviews-scraper` | Müşteri şikâyetleri | 500 | 0,002 $/yorum | 1,00 $ |
| `trudax/reddit-scraper-lite` | Problem sinyalleri | 1.000 sonuç | 0,0018 $/sonuç | 1,80 $ |
| `maximedupre/product-hunt-scraper` | Yeni ürünler | 200 | 0,0034 $/ürün | 0,70 $ |
| `harvestapi/linkedin-company` | TR müşteri şirket doğrulama (şirket sayfası, kişi yok) | 150 | 0,004 $/şirket | 0,60 $ |
| `apify/website-content-crawler` | Fiyat/doküman sayfaları | ~200 sayfa | compute | ~0,40 $ |
| **Toplam** | | | | **≈ 9–10 $** |

**Kullanıcı kararı (2026-11-30): Apify toplam üst sınırı 2 $.** Uygulanan: Reddit 400 gönderi (`automation-lab/reddit-scraper`, ≈0,47 $) + G2 150 yorum (≈0,98 $) + Capterra 150 yorum (≈0,30 $) ≈ **1,75 $**. Google araması Apify yerine ücretsiz web aramasıyla yapılır. Not: `trudax/reddit-scraper-lite` arama için Reddit oturum token'ı istediğinden kullanılamadı (2 başarısız çalıştırma, 0 $).

Senaryolar: **Yalın** ≈ 3,5 $ (yalnızca G2 + Reddit) · **Normal** ≈ 9,5 $ · **Geniş** ≈ 18 $ (yorum hacmi ×2, Crunchbase eklenir).

Kurallar: her çalıştırmadan önce bütçe kontrolü, sonuçlar `research/raw/` altında cache (gitignore), aynı sorgu tekrar çekilmez, başarısız çağrıda en fazla 2 kontrollü retry, 1 $ üzeri her tekil iş öncesi kullanıcı onayı.

## 3. Gizlilik

- API anahtarı yalnızca oturum scratchpad'inde; repo, rapor ve frontend'e yazılmaz. `.env.example` yalnızca değişken adını içerir.
- `potential-customers.csv`, fiyat/gelir varsayımları ve ham veriler: `telekom-firsat/research/private/` (gitignore).
- Kişisel veri (isim, e-posta, telefon) toplanmaz; yalnızca şirket ve unvan düzeyi.

## 4. Bilinen sınırlar

- G2/Capterra/Crunchbase/LinkedIn doğrudan okuma çoğunlukla bot korumalı; Apify olmadan bu kaynaklarda kapsam düşer, ikincil kaynak kullanılır ve raporlanır.
- Türkiye'de rakip bulunamaması "rakip yok" olarak yorumlanmayacak.
- Hukuki konular bilgilendirme amaçlıdır; kesin görüş gereken noktalar işaretlenir.
