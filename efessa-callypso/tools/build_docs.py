# -*- coding: utf-8 -*-
"""potansiyel-musteriler.json'dan lead-scoring ve satın alma sinyali belgelerini üretir."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "potansiyel-musteriler.json"), encoding="utf-8"))["kayitlar"]
ok = [r for r in D if r["durum"] == "Doğrulanmış uygun"]
part = [r for r in D if r["durum"] == "Kısmi doğrulama"]
out = [r for r in D if r["durum"] == "Elendi"]

def cnt(rows, key):
    c = {}
    for r in rows: c[r[key]] = c.get(r[key], 0) + 1
    return c

L = []
L.append("# Lead Scoring Analizi\n")
L.append("*Araştırma tarihi: 30.11.2026 · Veri: `data/potansiyel-musteriler.csv/.json` · Üretim: `tools/build_data.py`*\n")
L.append("## Yöntem\n")
L.append("| Bileşen | Maks. | Nasıl puanlandı |\n|---|---|---|")
L.append("| Ürün uyumu | 30 | Firmanın işlediği gıda ve proses adımlarının doğrulanmış EFESSA ürün gruplarıyla örtüşmesi |")
L.append("| Faaliyet | 20 | Endüstriyel ölçek ve faaliyetin web sitesinden doğrulanması |")
L.append("| Doğrulanmış sinyal | 20 | 2024–2026 tarihli, kaynaklı yatırım/kapasite/otomasyon haberi (tarihsiz veya eski sinyal düşük puan) |")
L.append("| Karar verici erişimi | 10 | Şirket ölçeği, isimle doğrulanmış yönetici, yayımlı kurumsal kanal |")
L.append("| Pazar | 10 | Hedef pazar puanından (S. Arabistan 10, Polonya/Romanya 9, BAE 7, BK 6, Almanya/Norveç 5, Hollanda/İspanya 4) |")
L.append("| Veri kalitesi | 10 | Web sitesi erişimi, kaynak sayısı, MX kaydı, tarih doğrulaması |")
L.append("\nSınıflar: **A 80–100 · B 60–79 · C 40–59 · Düşük 0–39.** Puan bir *uygunluk* ölçüsüdür, satın alma olasılığı değildir. Eksik veri puanı düşürür ve kayıtta açıkça yazılır.\n")
L.append("## Sayılar\n")
L.append(f"- Apify ile taranan arama sonucu: **723** (80 sorgu, 485 benzersiz alan adı)")
L.append(f"- Kayda alınıp incelenen şirket: **{len(D)}**")
L.append(f"- Doğrulanmış uygun: **{len(ok)}** · Kısmi doğrulama: **{len(part)}** · Elenen: **{len(out)}**")
c = cnt(ok, "sinif"); L.append(f"- Doğrulanmış uygunlarda sınıf dağılımı: A {c.get('A',0)} · B {c.get('B',0)} · C {c.get('C',0)}")
c = cnt(ok, "sirket_tipi"); L.append("- Tip dağılımı: " + " · ".join(f"{k} {v}" for k, v in c.items()))
c = cnt(ok, "ulke"); L.append("- Ülke dağılımı: " + " · ".join(f"{k} {v}" for k, v in sorted(c.items(), key=lambda x: -x[1])))
c = cnt(ok, "uygunluk_niyet_ayrimi"); L.append("- Uygunluk / niyet ayrımı: " + " · ".join(f"{k}: {v}" for k, v in c.items()))
L.append("\n## En güçlü 10 şirket\n")
L.append("| # | Şirket | Ülke | Tip | Ürün | Sinyal (tarih) | Puan |\n|---|---|---|---|---|---|---|")
for r in ok[:10]:
    L.append(f"| {r['sira']} | [{r['sirket_adi']}]({r['web_sitesi']}) | {r['ulke']} | {r['sirket_tipi']} | {r['eslesen_efessa_urunu'].split(' (')[0]} | {r['yatirim_sinyali'][:110]}… ({r['sinyal_tarihi']}) [kaynak]({r['kaynak_url']}) | **{r['uygunluk_puani']}** {r['sinif']} |")
L.append("\n## Tüm doğrulanmış uygun şirketler (puan bileşenleri)\n")
L.append("| # | Şirket | Ülke | Tip | Ürün 30 | Faal. 20 | Sinyal 20 | KV 10 | Pazar 10 | Veri 10 | Toplam | Sınıf | Güvenilirlik |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in ok:
    L.append(f"| {r['sira']} | {r['sirket_adi']} | {r['ulke']} | {r['sirket_tipi']} | {r['puan_urun_uyumu_30']} | {r['puan_faaliyet_20']} | {r['puan_sinyal_20']} | {r['puan_karar_verici_erisimi_10']} | {r['puan_pazar_10']} | {r['puan_veri_kalitesi_10']} | **{r['uygunluk_puani']}** | {r['sinif']} | {r['veri_guvenilirligi']} |")
L.append("\n## Kısmi doğrulama (listeye alınmadı)\n")
for r in part:
    L.append(f"- **{r['sirket_adi']}** ({r['ulke']}): {r['notlar'] or r['yatirim_sinyali']} — [kaynak]({r['kaynak_url']})")
L.append("\n## Elenenler (müşteri gibi gösterilmedi)\n")
L.append("| Şirket | Ülke | Neden |\n|---|---|---|")
for r in out:
    L.append(f"| {r['sirket_adi']} | {r['ulke']} | {r['elenme_nedeni']}{' – ' + r['notlar'] if r['notlar'] else ''} |")
L.append("\n## Eksik veri ve kullanım uyarıları\n")
L.append("- Kişi e-postası **üretilmedi ve doğrulanmadı**. 'MX mevcut' yalnızca alan adının e-posta alabildiğini gösterir.")
L.append("- Karar verici isimleri yalnızca sektör basını veya şirket sitesinde açıkça geçtiğinde yazıldı (2 kayıt). Diğerlerinde departman/pozisyon önerildi.")
L.append("- Büyük gruplarda (Almarai, JBS, Lerøy, Cranswick) ana hat tedarikçisi seçilmiş olabilir; tamamlayıcı ekipman konumlaması önerilir.")
open(os.path.join(ROOT, "docs", "lead-scoring-analizi.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

S = []
S.append("# Satın Alma Sinyalleri\n")
S.append("*Araştırma tarihi: 30.11.2026 · Her sinyal kaynak URL ve yayın tarihiyle; tarih teyit edilemeyenler ayrıca işaretlendi.*\n")
S.append("Değerlendirilen sinyal türleri: yeni fabrika, kapasite artışı, yeni üretim hattı, otomasyon, yeni ürün, mühendislik/operatör ilanı, paketleme yatırımı, AB fonlu teklif çağrısı, distribütörlük arayışı.\n")
S.append("> Sinyal = yatırım hareketinin kamuya açık kanıtı. Sinyal, EFESSA'dan satın alma niyeti **değildir**; ekipman tedarikçisi seçilmiş olabilir.\n")
groups = [("Doğrulanmış (2024–2026, tarihli kaynak)", lambda r: r["sinyal_tarihi"][:4] in ("2024","2025","2026")),
          ("Tarihi doğrulanamayan", lambda r: r["sinyal_tarihi"] == "Doğrulanamadı"),
          ("Eski / güncel olmayan (puan dışı)", lambda r: r["sinyal_tarihi"][:4] in ("2010","2018","2023"))]
for title, f in groups:
    rows = [r for r in D if r["durum"] != "Elendi" and r["yatirim_sinyali"] != "Bulunamadı" and f(r)]
    S.append(f"\n## {title} ({len(rows)})\n")
    S.append("| Şirket | Ülke | Sinyal | Tarih | Kaynak | EFESSA için anlamı |\n|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda x: x["sinyal_tarihi"], reverse=True):
        S.append(f"| {r['sirket_adi']} | {r['ulke']} | {r['yatirim_sinyali']} | {r['sinyal_tarihi']} | [link]({r['kaynak_url']}) | {r['notlar'] or r['uygunluk_gerekcesi']} |")
S.append("\n## Elenen sinyaller\n")
for r in out:
    if r["yatirim_sinyali"] != "Bulunamadı":
        S.append(f"- {r['sirket_adi']}: {r['yatirim_sinyali']} → {r['elenme_nedeni']} ([kaynak]({r['kaynak_url']}))")
S.append("\n## Pazar düzeyinde sinyaller\n")
S.append("- Suudi Arabistan kanatlı eti öz yeterliliği 2025'te %75; Vision 2030 hedefi %90 (SPA, MEP Expo paylaşımları) — kapasite yatırımı süreceğine işaret ediyor.")
S.append("- Suudi Arabistan'ın HS 8438.50 ithalatı 2023'te 40,1 M USD → 2024'te 78,0 M USD (UN Comtrade).")
S.append("- Romanya kanatlı ihracatı 2025'te rekor seviyede (lantulalimentar.ro).")
S.append("- Middle East Poultry Expo, Riyad, 4–6 Ekim 2026 (5. edisyon); BAADER 2027 edisyonunu duyurdu — rakipler bölgede aktif.")
open(os.path.join(ROOT, "docs", "satin-alma-sinyalleri.md"), "w", encoding="utf-8").write("\n".join(S) + "\n")
print("ok", len(ok), len(part), len(out))
