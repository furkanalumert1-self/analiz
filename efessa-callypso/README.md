# EFESSA × Callypso

Yurt dışı B2B müşteri kazanımı ve ihracat büyüme analizi — EFESSA (efessa.com) için CallypsoTech tarafından hazırlanmıştır. Araştırma tarihi: 30.11.2026.

**Sunum:** https://efessa-callypso.vercel.app/ (Vercel projesi `efessa-callypso`; `noindex` — bu bir erişim güvenliği değildir)

## İçerik
| Klasör | İçerik |
|---|---|
| `site/` | Statik sunum sitesi (deploy edilen tek klasör). `data.js` otomatik üretilir. |
| `data/` | `potansiyel-musteriler.csv` ve `.json` — 90 kayıt (67 doğrulanmış uygun, 5 kısmi, 18 elenen), kaynak URL ve puan bileşenleriyle |
| `docs/` | Müşteriyle paylaşılabilir belgeler: yönetici özeti, şirket analizi, hedef pazar, ICP, lead scoring, satın alma sinyalleri, örnek e-postalar, Loom metni, 30 günlük pilot, ROI, kaynaklar, doğrulanamayan bilgiler |
| `tools/` | `build_data.py` (veri seti + site verisi), `build_docs.py` (scoring ve sinyal belgeleri) |
| `internal/` | **Git'e alınmaz** (`.gitignore`). Fiyatlandırma ve maliyet, rakip analizi, teknik mimari, Callypso yetenek analizi, toplantı hazırlığı. Bu depo public olduğu için iç belgeler burada tutulmaz. |

## Yeniden üretme
```bash
python3 efessa-callypso/tools/build_data.py
python3 efessa-callypso/tools/build_docs.py
```

## Kurallar
- Kişi e-postası üretilmez; yalnızca kurumsal kanal ve alan adı MX durumu kaydedilir.
- API anahtarları repoya ve istemci koduna girmez.
- Hiçbir e-posta EFESSA onayı olmadan gönderilmez.
