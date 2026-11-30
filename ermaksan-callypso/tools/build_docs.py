# -*- coding: utf-8 -*-
"""lead-scoring.md ve satin-alma-sinyalleri.md belgelerini veri setinden üretir.
Çalıştırma: python3 ermaksan-callypso/tools/build_docs.py (önce build_data.py)"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "potansiyel-musteriler.json"), encoding="utf-8"))
U = [d for d in D if d["durum"] == "Doğrulanmış uygun"]; U.sort(key=lambda d: -d["puan"])
K = [d for d in D if d["durum"] == "Kısmi doğrulama"]
E = [d for d in D if d["durum"].startswith("Elendi")]
ar = sum(d["adet"] for d in D); el = sum(d["adet"] for d in E)

L = []
L.append("# Lead Scoring — Ermaksan Potansiyel Müşterileri\n")
L.append(f"Araştırma tarihi: 30.11.2026 · Araştırılan şirket: **{ar}** · Doğrulanmış uygun: **{len(U)}** · Kısmi doğrulama: **{len(K)}** · Elenen: **{el}**\n")
L.append("> **Önemli:** Puan, araştırma ve iletişim önceliğini gösterir; bir şirketin dişli veya redüktör satın alma olasılığını ya da aktif bir satın alma talebini **göstermez**. \"Doğrulanmış uygun\" ifadesi şirketin var olduğunu, web sitesinin erişilebilir olduğunu ve faaliyetinin Ermaksan ürünleriyle teknik olarak örtüştüğünü ifade eder.\n")
L.append("## Model (100 puan)\n")
L.append("| Bileşen | Maks. | Nasıl verildi |\n|---|---|---|")
L.append("| Ermaksan ürün eşleşmesi | 30 | Ürettiği makinenin ana tahriki doğrudan bir Ermaksan ürünüyse 28–30; dolaylı/kısmi 14–24; distribütörde marka çakışması varsa düşürüldü |")
L.append("| Şirket faaliyet alanı | 20 | Sektöre özel OEM ve bakım şirketi 18–20; büyük, dikey entegre grup 14–18 |")
L.append("| Doğrulanmış ticari sinyal | 20 | Tarihli ve kaynaklı yatırım/kapasite/yeni ürün = 12–20; tarihsiz veya zayıf = 4–8; yok = 0 |")
L.append("| Karar vericiye erişilebilirlik | 10 | KOBİ + künyede yönetici adı 9; KOBİ 6–8; büyük grup / merkezi satın alma 2–4 |")
L.append("| Hedef pazar uygunluğu | 10 | hedef-pazar-analizi.md ülke puanından (Polonya, Almanya 10; İtalya 9; Fransa 8; Hollanda, BK 7 …) |")
L.append("| Veri kalitesi | 10 | Site doğrudan okundu + ürün anahtar kelimesi + MX = 8–10; dolaylı kaynak 3–6 |\n")
L.append("Segmentler: **A** 80–100 · **B** 60–79 · **C** 40–59 · **Düşük öncelik** 0–39\n")
L.append(f"Dağılım (doğrulanmış uygun): A = {sum(1 for d in U if d['sinif']=='A')}, B = {sum(1 for d in U if d['sinif']=='B')}, C = {sum(1 for d in U if d['sinif']=='C')}\n")
L.append("## Doğrulanmış uygun şirketler\n")
L.append("| # | Şirket | Ülke | Tip | Eşleşen ürün | Ürün | Faal. | Sinyal | Erişim | Pazar | Veri | **Puan** | Sınıf |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, d in enumerate(U, 1):
    b = d["puan_bilesenleri"]; tip = d["sirket_tipi"].split("—")[1].strip()
    L.append(f"| {i} | [{d['sirket']}]({d['web']}) | {d['ulke']} | {tip} | {', '.join(d['urun_kodlari'])} | {b['urun']} | {b['faaliyet']} | {b['sinyal']} | {b['erisim']} | {b['pazar']} | {b['veri']} | **{d['puan']}** | {d['sinif']} |")
L.append("\nÜrün kodları: YEM yem karma · GUBRE katı gübre römorku · BALYA balya parçalama · TWIN twinshaft · PAN panmikser/planet mikser · TRANS transmikser · KONV konveyör · HELZ helezon · PLAN planet · AGIR ağır hizmet/özel grup · KULE kule dönüş · SHRED shredder · HADDE haddehane · VINC vinç/halat tamburu · DISLI özel dişli · KAPLIN kaplin · BAKIM yedek dişli/yenileme\n")
L.append("## Kısmi doğrulama\n")
L.append("| Şirket | Ülke | Puan | Neden kısmi |\n|---|---|---|---|")
for d in K: L.append(f"| {d['sirket']} | {d['ulke']} | {d['puan']} | {d['not'] or d['neden_potansiyel']} |")
L.append("\n## Elenen şirketler\n")
L.append("| Şirket | Ülke | Neden |\n|---|---|---|")
for d in E: L.append(f"| {d['sirket']} | {d['ulke']} | {d['durum'].replace('Elendi — ','')}: {d['neden_potansiyel']} |")
open(os.path.join(ROOT, "docs", "lead-scoring.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

S = []
S.append("# Satın Alma ve Ticari Sinyaller\n")
S.append("Araştırma tarihi: 30.11.2026. Kaynak: Apify Google Search (40 sinyal sorgusu) + şirket web siteleri. Her sinyal kaynak bağlantısıyla verilmiştir.\n")
S.append("> Bir yatırım, yeni model veya kapasite artışı haberi, şirketin Ermaksan'dan veya herhangi bir tedarikçiden redüktör/dişli satın alacağı anlamına **gelmez**. Sinyaller yalnızca iletişim zamanlaması ve kişiselleştirme için kullanılır.\n")
S.append("## Sinyal türleri ve ağırlık\n")
S.append("| Tür | Örnek | Puan etkisi |\n|---|---|---|")
S.append("| Yeni fabrika / kapasite artışı | Peecon Etten-Leur genişlemesi, Storti yeni üretim binası, Siloking 'Werk 2025', Loibl yeni yerleşke | 16–20 |")
S.append("| Yeni makine modeli / ürün hattı | Trioliet Triotrac L Farmer Edition, Metal-Fach Agro Truck, CIFA E10, Intertech FEED Line | 10–16 |")
S.append("| Yeni ülkeye açılma / iştirak | NISBAU Middle East (2023), Storti Poland | 8–12 |")
S.append("| Yeni distribütörlük / tedarikçi çeşitlendirme | Advanced Drives – Türk redüktör markası distribütörlüğü (2025) | 12–14 |")
S.append("| Satın alma / birleşme | Rotamec'in servis şirketleri satın alması | 12 |")
S.append("| Negatif sinyal | Kaiser Anlagen iflası (Kasım 2026) → elendi | eleme |\n")
S.append("## Kaynaklı sinyal listesi\n")
S.append("| Şirket | Ülke | Sinyal | Tarih | Kaynak | Durum |\n|---|---|---|---|---|---|")
sig = [d for d in D if d["sinyal"]]
sig.sort(key=lambda d: (d["sinyal_tarihi"] or "0000"), reverse=True)
for d in sig:
    src = f"[bağlantı]({d['sinyal_kaynagi']})" if d["sinyal_kaynagi"] else "—"
    S.append(f"| {d['sirket']} | {d['ulke']} | {d['sinyal']} | {d['sinyal_tarihi'] or 'tarih belirtilmemiş'} | {src} | {d['durum']} |")
S.append(f"\nToplam kaynaklı sinyal: {len(sig)}. Tarihi belirtilmemiş sinyaller düşük puanla değerlendirilmiş ve ilk temas öncesi yeniden kontrol edilmelidir.\n")
S.append("## Sinyal bulunamayan öncelikli firmalar\n")
S.append("Aşağıdaki firmalar ürün uyumu yüksek olduğu için listede kalmıştır, ancak kamuya açık yatırım/genişleme haberi bulunamamıştır: " + ", ".join(d["sirket"] for d in U if not d["sinyal"] and d["puan_bilesenleri"]["urun"] >= 28) + ".\n")
open(os.path.join(ROOT, "docs", "satin-alma-sinyalleri.md"), "w", encoding="utf-8").write("\n".join(S) + "\n")
print("ok", len(U), len(K), el, len(sig))
