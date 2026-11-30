# Telekom Fırsat Araştırması

Amerika ve Avrupa'da ticari olarak kullanılan, Türkiye'de bulunmayan veya yetersiz kalan VoIP/telekomünikasyon yazılımlarının araştırması ve Türkiye için ürün fırsatı analizi (30 Kasım 2026).

**Sonuç:** Tek ürün olarak "Contact Center Güvence Platformu" önerilir — **HatNabzı** (0850/444 numara ve IVR sentetik izleme) ile başlanıp **KayıtGüvence**'ye (çok üreticili kayıt bütünlüğü denetçisi) genişlenir. Ayrıntı: [research/final-recommendation.md](research/final-recommendation.md).

## İçerik

| Dosya | Açıklama |
|---|---|
| `research/research-plan.md` | Araştırma planı ve Apify maliyet tahmini |
| `research/global-products.json` / `.csv` | 126 global ürün |
| `research/turkey-competitors.json` | Türkiye oyuncuları ve kategori bazında rekabet sınıflandırması |
| `research/problem-discovery.md` | Reddit/G2/web kaynaklı problem analizi |
| `research/opportunity-ranking.json` | 20 fırsatın 11 kriterli puanlaması |
| `research/top-20-opportunities.md` | En iyi 20 fırsat |
| `research/top-5-business-models.md` | En iyi 5 için iş modeli ve MVP planı |
| `research/technical-architecture.md` | Teknik mimari |
| `research/pricing-strategy.md` | Fiyatlandırma ve gelir senaryoları |
| `research/sales-strategy.md` | ICP, filtreler, cold email şablonları |
| `research/regulatory-analysis.md` | BTK, KVKK, BDDK, ticari ileti |
| `research/sources.md` | Kaynaklar |
| `research/research-limitations.md` | Sınırlamalar |
| `research/final-recommendation.md` | Nihai karar raporu |
| `research/potential-customers.csv` | **Gizli** — git'e girmez (101 şirket) |
| `dashboard/` | Next.js + TypeScript araştırma dashboard'u (12 sayfa) |

## Verileri yeniden üretme

```bash
python3 -I research/scripts/build.py   # JSON/CSV + dashboard/data
python3 -I research/scripts/gen_md.py  # top-20 ve sources.md
```

Kaynak veriler `research/scripts/*_data.py` içinde; gizli müşteri verisi `research/private/` altında (gitignore).

## Dashboard

```bash
cd dashboard
npm install
npm run dev            # http://localhost:3000
npm run build          # herkese açık statik çıktı (out/), müşteri listesi hariç
npm run build:private  # müşteri listesi dahil (yalnızca yerel kullanım)
```

Vercel: proje kökü `telekom-firsat/dashboard`, framework Next.js, statik export (`out/`). Sayfalar `noindex`. Herkese açık build potansiyel müşteri listesini içermez.

## Gizlilik

- Apify anahtarı repoda yoktur; `.env.example` yalnızca değişken adını içerir.
- Ham Apify verisi ve müşteri listesi `research/private/` ve `research/potential-customers.csv` altında, git dışındadır.
- Kişi verisi (isim, e-posta, telefon) toplanmamıştır.
