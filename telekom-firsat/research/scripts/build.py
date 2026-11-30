"""Araştırma verilerinden JSON/CSV çıktıları ve dashboard verisini üretir.
Kullanım: python3 -I telekom-firsat/research/scripts/build.py"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
ROOT = os.path.dirname(RES)
sys.path.insert(0, HERE)
import products_data as pd, opportunities_data as od, turkey_data as td
DATE = "2026-11-30"
CATS = {"A":"VoIP ve SIP yönetimi","B":"Çağrı merkezi teknolojileri","C":"Çağrı kayıt ve uyumluluk","D":"Telekomünikasyon güvenliği",
        "E":"Maliyet optimizasyonu","F":"AI ses teknolojileri","G":"Geliştirici araçları","H":"Operatör / MSP çözümleri","I":"Niş / yükselen"}
KEYS = ["sirket","urun","web","kurulus_yili","merkez_ulke","kategori","problem","hedef_musteri","ozellikler","fiyat_modeli","aylik_fiyat",
        "yatirim","api","farklilasma","kaynaklar","kanit","tr_durumu"]
prods = []
for i, row in enumerate(pd.P, 1):
    d = dict(zip(KEYS, row)); d["id"] = i; d["kategori_ad"] = CATS[d["kategori"]]; d["arastirma_tarihi"] = DATE
    d["kullanilan_teknolojiler"] = "bilinmiyor"; d["musteri_referanslari"] = "bilinmiyor"; d["gelir"] = "bilinmiyor"
    prods.append(d)
opps = []
for o in od.O:
    o = dict(o); o["skor"] = od.weighted(o["puan"]); opps.append(o)
opps.sort(key=lambda x: -x["skor"])
for i, o in enumerate(opps, 1): o["sira"] = i
out = dict(meta=dict(tarih=DATE, agirliklar=od.WEIGHTS, kriterler=od.CRIT_LABELS), firsatlar=opps)

def dump(path, obj):
    with open(path, "w", encoding="utf-8") as f: json.dump(obj, f, ensure_ascii=False, indent=1)
dump(os.path.join(RES, "global-products.json"), prods)
with open(os.path.join(RES, "global-products.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); cols = ["id"] + KEYS[:6] + ["kategori_ad"] + KEYS[6:] + ["arastirma_tarihi"]; w.writerow(cols)
    for p in prods: w.writerow([" | ".join(p[c]) if isinstance(p[c], list) else p[c] for c in cols])
dump(os.path.join(RES, "opportunity-ranking.json"), out)
dump(os.path.join(RES, "turkey-competitors.json"), dict(tarih=DATE, oyuncular=td.TR_PLAYERS, harita=td.TR_MAP))

# Dashboard verisi (herkese açık)
DD = os.path.join(ROOT, "dashboard", "data"); os.makedirs(DD, exist_ok=True)
dump(os.path.join(DD, "products.json"), prods); dump(os.path.join(DD, "opportunities.json"), out)
dump(os.path.join(DD, "turkey.json"), dict(oyuncular=td.TR_PLAYERS, harita=td.TR_MAP, kategoriler=CATS))

# Gizli müşteri listesi
priv = os.path.join(RES, "private")
if os.path.exists(os.path.join(priv, "customers_data.py")):
    sys.path.insert(0, priv); import customers_data as cd
    ck = ["urun_id","sirket","web","sektor","sehir","buyukluk","neden","karar_verici"]
    rows = [dict(zip(ck, r)) for r in cd.C]
    names = {o["id"]: o["ad"] for o in opps}
    with open(os.path.join(RES, "potential-customers.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["urun","sirket","web_sitesi","sektor","sehir","tahmini_buyukluk","neden_potansiyel","hedef_karar_verici","kaynak_url"])
        for r in rows: w.writerow([names[r["urun_id"]], r["sirket"], r["web"], r["sektor"], r["sehir"], r["buyukluk"], r["neden"], r["karar_verici"], r["web"]])
    os.makedirs(os.path.join(DD, "private"), exist_ok=True)
    dump(os.path.join(DD, "private", "customers.json"), rows)
    print("müşteri:", len(rows))
print("ürün:", len(prods), "fırsat:", len(opps))
for o in opps: print(o["sira"], o["skor"], o["kanit"], o["ad"])
