# Ermaksan × Callypso

Yurt dışı B2B müşteri kazanımı ve teknik satış otomasyonu örnek çalışması — Ermaksan Makina Dişli (ermaksandisli.com.tr) için CallypsoTech tarafından hazırlanmıştır. Araştırma tarihi: 30.11.2026.

**Sunum:** https://ermaksan-callypso.vercel.app/ (Vercel projesi `ermaksan-callypso`; `noindex` — bu bir erişim güvenliği değildir)
**PDF:** `pdf/Ermaksan_Callypso_Ornek_Calisma.pdf` (6 sayfa, 16:9)

## İçerik
| Klasör | İçerik |
|---|---|
| `site/` | Statik sunum sitesi (deploy edilen tek klasör). `data.js` otomatik üretilir. |
| `data/` | `potansiyel-musteriler.csv` / `.json` — 149 firma (96 doğrulanmış uygun, 15 kısmi, 38 elenen), kaynak URL ve puan bileşenleriyle |
| `docs/` | Yönetici özeti, şirket analizi, ürün-sektör, hedef pazar, ICP, lead scoring, satın alma sinyalleri, teknik RFQ, teklif takibi, örnek e-postalar, Loom metni, müşteri e-postası, 30 günlük pilot, ROI, kaynaklar, doğrulanamayan bilgiler |
| `pdf/` | PDF kaynağı (`sunum.html`), QR kod ve çıktı PDF |
| `tools/` | `build_data.py` (veri seti + site verisi), `build_docs.py` (scoring ve sinyal belgeleri) |
| `internal/` | **Git'e alınmaz** (`.gitignore`). Fiyatlandırma ve maliyet, CoreMagnet rakip analizi, teknik mimari, Callypso yetenek analizi, toplantı hazırlığı. Depo public olduğu için iç belgeler burada tutulmaz. |

## Yeniden üretme
```bash
python3 ermaksan-callypso/tools/build_data.py
python3 ermaksan-callypso/tools/build_docs.py
```

## Kurallar
- Kişi e-postası üretilmez; yalnızca kurumsal kanal ve alan adı MX durumu kaydedilir.
- API anahtarları repoya ve istemci koduna girmez.
- Hiçbir e-posta Ermaksan onayı olmadan gönderilmez; RFQ ve teklif takip ekranları simülasyondur.
