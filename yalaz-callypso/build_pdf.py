# -*- coding: utf-8 -*-
"""6 sayfalık A4 PDF özeti üretir:  python3 build_pdf.py  → site/Yalaz_Boya_CallypsoTech_Ihracat_Analizi.pdf"""
import html, os, re, subprocess
from data import *

D = os.path.dirname(os.path.abspath(__file__))
esc = html.escape
strip = lambda s: re.sub(r"<[^>]+>", "", s)
short = lambda s, n: s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"
URL = "https://yalaz-boya-callypso.vercel.app/"
PDF = "Yalaz_Boya_CallypsoTech_Ihracat_Analizi.pdf"


def page(n, title, body):
    return f"""<section class="pg"><div class="top"><span>Yalaz Boya × CallypsoTech · İhracat müşteri bulma ön analizi</span><span>{n} / 6</span></div>
{('<h2>' + title + '</h2>') if title else ''}{body}
<div class="foot">Kontrol tarihi {CHECK} · Etiketler: <b class="ok">D</b> kaynakta doğrulandı · <b class="cl">B</b> şirket beyanı · <b class="hy">H</b> CallypsoTech hipotezi · <b class="q">T</b> Yalaz teyidi gerekir · Kaynaklı tam sürüm: {URL}</div></section>"""


P = []
# ---------- 1 · kapak ve özet
P.append(page(1, "", f"""
<div class="cover"><p class="eye">Ön analiz · Aralık 2026 · Hazırlayan: CallypsoTech</p>
<h1>Yalaz Boya için ihracat müşteri bulma:<br>ürün, pazar ve aday firma ön analizi</h1>
<p class="lead">Yalaz Boya'nın web sitesi, ürün sayfaları, teknik belgeleri ve kamuya açık kaynaklarla hazırlandı. Mevcut ihracat ülkeleri, distribütörler, kapasite ve fiyat bilgisi henüz Yalaz'dan alınmadığı için pazar ve firma önerileri <b>birlikte doğrulanacak başlangıç önerileridir</b>.</p></div>
<h3>Yönetici özeti · 5 tespit</h3>
<ol class="obs">
<li><b>Geniş ürün yelpazesi.</b> Sitede 11 ürün grubu ve 124 ürün sayfası var. İnşaat boyalarında üreticilik belgeyle destekleniyor; diğer gruplarda yalnızca genel beyan var <b class="cl">B</b>. Aksesuarlar büyük olasılıkla ticari ürün.</li>
<li><b>Yurt dışı kayıt geçmişi.</b> 19 adet Avrasya Ekonomik Birliği tescil belgesi (SGR) listeleniyor: Rusya, Belarus, Kırgızistan, Dağıstan <b class="ok">D</b>. Bugün hangi ülkelere satış yapıldığı bilinmiyor <b class="q">T</b>.</li>
<li><b>Teknik dosya darboğaz olabilir.</b> Yabancı alıcı ilk olarak İngilizce teknik föy (TDS) ve güvenlik bilgi formu (SDS) ister. Sitedeki TDS'ler Türkçe ve 2020 tarihli, SDS yalnızca 1 üründe ve eski formatta; TSE belgesi bağlantısı 2022'de süresi dolmuş tek bir dosyayı açıyor <b class="ok">D</b>.</li>
<li><b>En uygun alıcılar B2B uygulayıcılar.</b> Epoksi zemin uygulayıcıları, korozyon koruma firmaları, oto boya toptancıları ve yol işaretleme yüklenicileri; bunlar marka bilinirliğinden çok teknik uyum, numune ve uygulama desteğine bakar <b class="hy">H</b>.</li>
<li><b>Türk boyası komşu pazarlarda güçlü.</b> 2025'te Türkiye, Gürcistan'ın solvent bazlı boya ithalatının %43'ünü, Azerbaycan'ınkinin %64'ünü sağladı; Sırbistan'da pay yalnızca %3 <b class="ok">D</b>.</li>
</ol>
<div class="g3">
<div class="box"><h4>Öncelikli ürün grupları</h4><p>① Epoksi zemin sistemleri<br>② Endüstriyel / antikorozif boya<br>③ Oto boya + tiner<br><small>Yol çizgi: belge teyidine bağlı.</small></p></div>
<div class="box"><h4>Pazar önerileri</h4><p>1 Gürcistan<br>2 Azerbaycan<br>3 Sırbistan (yalnızca test)<br><small>Ticaret verisi ve görünür alıcı sayısına göre; Yalaz'ın önceliği değildir.</small></p></div>
<div class="box"><h4>Bu dokümanda</h4><p>20 aday firma (13 alıcı adayı, 7 kontrol), sinyal değerlendirme yöntemi, lead sonrası adımlar, yanıt yönetimi ve pilot önerisi.</p></div></div>
<h3>Öne çıkan 3 aday</h3>
<table class="t sm"><thead><tr><th style="width:27%">Firma</th><th>Neden öncelikli?</th><th style="width:25%">Yalaz ürün grubu</th></tr></thead><tbody>
<tr><td><b>Opinio Style</b><br><span class="s">Gürcistan · zemin uygulayıcısı</span></td><td>Epoksi, self-leveling ve poliüretan zemin sistemlerini kendisi kuruyor; yurt dışında da proje yapıyor.</td><td>Solventsiz self-leveling, şeffaf epoksi</td></tr>
<tr><td><b>Epoxy Flooring MMC</b><br><span class="s">Azerbaycan · zemin + çelik koruma</span></td><td>Zemin, kumlama ve metal konstrüksiyon boyamasını birlikte yapıyor; iki Yalaz grubuna aynı anda uyuyor.</td><td>Epoksi zemin + antikorozif sistem</td></tr>
<tr><td><b>REFFIX LLC</b><br><span class="s">Gürcistan · oto boya toptancısı</span></td><td>Tiflis ve Batum'da dağıtım; sitesi güncel (blog 07.11.2026) ve yeni refinish ürünleri ekliyor (aktiflik göstergesi).</td><td>2K akrilik, sentetik oto boyası, tiner</td></tr>
</tbody></table>
<p class="note"><b>Yöntem:</b> Firmaların web siteleri, LinkedIn, rehber kayıtları, ihale ve haber kaynakları ile UN Comtrade ticaret verisi tarandı. Konşimento, gümrük veya sevkiyat verisi kullanılmadı. Bu adaylarda tarihli satın alma sinyali azdır; öncelik ürün uyumuna göre verildi. Kişi adı ve e-posta yer almıyor, yalnızca ulaşılması gereken roller belirtildi.</p>
<h3>Önerilen sonraki adımlar</h3>
<div class="g3 steps">
<div class="box"><h4>1 · Tanışma görüşmesi</h4><p class="s">Mevcut ihracat ülkeleri ve distribütörler, öncelikli 1–2 ürün grubu, üretici/ticari ürün ayrımı, hariç tutulacak firmalar.</p></div>
<div class="box"><h4>2 · Teknik dosya</h4><p class="s">Pilot ürünler için İngilizce TDS, güncel SDS ve geçerli ürün belgelerinin hazırlanması; numune, MOQ ve ambalaj bilgisi.</p></div>
<div class="box"><h4>3 · Pilot</h4><p class="s">1 pazar × 1 ürün grubu ile başlamak; her temas ve teklif Yalaz onayıyla, sonuçlar ölçülerek (sayfa 6).</p></div></div>
"""))

# ---------- 2 · profil
pr = "".join(f"<tr><td><b>{esc(g)}</b></td><td class='c'>{n}</td><td>{esc(short(ex,95))}</td><td>{esc(short(buy,90))}</td><td>{esc(short(strip(role),75))}</td></tr>" for g, n, ex, base, buy, role, _ in PORTFOLIO)
conf = "".join(f"<li>{esc(x)}</li>" for x in CONFIRM)
P.append(page(2, "Yalaz Boya'nın ürün profili ve ihracata hazırlık durumu", f"""
<p class="s">Kaynak: yalazboya.com.tr ürün grubu sayfaları <b class="ok">D</b>. "Üretici rolü" sütunu, o grupta Yalaz'ın üretici olduğunu gösteren kanıtın gücünü belirtir.</p>
<table class="t xs"><thead><tr><th style="width:11%">Ürün grubu</th><th>Ürün</th><th style="width:30%">Örnek ürünler</th><th style="width:27%">Olası yabancı alıcı</th><th style="width:22%">Üretici rolü · kanıt</th></tr></thead><tbody>{pr}</tbody></table>
<div class="g2">
<div class="box"><h4>Teknik dosya bulguları <b class="ok">D</b></h4><ul class="qs s">
<li>102 üründe TDS bağlantısı var; hepsi Türkçe, Rev. 03, 28.02.2020.</li>
<li>SDS yalnızca Yalaz Plus'ta; 2020 tarihli, eski AB formatında (67/548/EEC).</li>
<li>"TSE Belgesi" bağlantısı 102 üründe aynı dosya: TS 5808, su bazlı iç cephe boyası, geçerlilik 10.01.2022, eski unvan.</li>
<li>MMA yol boyası: Türkçe sayfa "inceltmeden", İngilizce sayfa "%5–10 inceltme" diyor.</li>
<li>Yurt dışı bayi listesi yok; ayrı export@ adresi var.</li></ul></div>
<div class="box"><h4>Kısa sözlük</h4><p class="s"><b>TDS:</b> teknik föy (kuruma, sarfiyat, uygulama) · <b>SDS:</b> güvenlik bilgi formu; kimyasal ürün ithalatında istenir · <b>HS kodu:</b> gümrük ürün kodu (3208 solvent bazlı, 3209 su bazlı boya, 3814 tiner) · <b>MOQ:</b> minimum sipariş · <b>Incoterms:</b> teslim şekli (EXW, FOB…) · <b>Refinish:</b> oto tamir boyası · <b>Self-leveling:</b> kendiliğinden yayılan zemin kaplaması · <b>SGR:</b> Avrasya Ekonomik Birliği devlet tescil belgesi.</p></div></div>
<h3>Yalaz'ın teyit etmesi gerekenler <b class="q">T</b></h3><ul class="qs two s">{conf}</ul>
"""))

# ---------- 3 · ürün→alıcı ve pazarlar
mt = "".join(f"<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td><td>{esc(e)}</td></tr>" for a, b, c, d, e in MATCH[:6])
f = lambda x, d: f"{x:.{d}f}".replace(".", ",")
mk = ""
for m in MARKETS:
    tr = " · ".join(f"HS {h}: {f(w25,1)} mn $ ithalat, Türkiye %{p25} ({k25}.)" for h, w24, t24, p24, k24, w25, t25, p25, k25, top in TRADE[m["name"]][:2])
    mk += f"""<div class="mk"><div class="mh"><span class="rk">{m['rank']}</span><b>{m['name']}</b><span class="s"> · güven: {m['conf']}</span></div>
<p class="s"><b>Odak:</b> {esc(m['fit'])}<br><b>2025 verisi <b class="ok">D</b>:</b> {tr}<br><b>Risk:</b> {esc(strip(m['risk']))}</p></div>"""
P.append(page(3, "Hangi ürün kime satılır ve nerede başlanmalı", f"""
<p class="s">Her ürün grubu için en olası yabancı alıcı ve satın alma kararını kimin verdiği <b class="hy">H</b>. Uygunluk; ürün yelpazesi, belge hazırlığı ve rekabete göre verildi.</p>
<table class="t xs"><thead><tr><th style="width:17%">Ürün grubu</th><th style="width:21%">Alıcı türü</th><th style="width:17%">Karar verici</th><th>Alıcı nasıl satın alır</th><th style="width:11%">Uygunluk</th></tr></thead><tbody>{mt}</tbody></table>
<p class="s">Marin ve özel amaçlı ürünler düşük öncelikte; private label Yalaz'ın modeli teyit edilmeden önerilmedi.</p>
<h3>3 pazar önerisi</h3>
<p class="s">Kaynak: UN Comtrade, ülkenin 2025 boya ithalatı (milyon USD) ve Türkiye'nin payı/sırası. Ticaret verisi pazarın Türk boyasına açıklığını gösterir; tek bir firmanın alım niyetini göstermez.</p>
{mk}
"""))

# ---------- 4 · adaylar
cr = ""
for i, c in enumerate(CANDS, 1):
    k = "Alıcı" if c["kind"] == "buyer" else "Kontrol"
    cr += f"""<tr><td>{i}</td><td><b>{esc(c['n'])}</b><br><span class="s">{esc(c['c'].split(' /')[0])} · {esc(short(c['t'],46))}</span></td><td>{k}</td><td>{esc(short(strip(c['grp']),50))}</td><td>{esc(short(strip(c['sig']),62))}</td><td class="sc s{c['score']}">{c['score']}<br><span class="s">{esc(c['conf'].split(' (')[0])}</span></td></tr>"""
P.append(page(4, "Aday firmalar (20)", f"""
<p class="s"><b>Alıcı adayı:</b> Yalaz ürünlerini satın alabilecek firma. <b>Kontrol:</b> rakip marka temsilciliği veya düşük uyum nedeniyle önce doğrulanması gereken firma. <b>Puan (1–5):</b> ürün uyumu + sinyal + erişilebilirlik; güven, bilginin ne kadar doğrulandığını gösterir. Bu firmalar Yalaz müşterisi veya kesin alıcı değildir; kaynaklar web sürümünde ve adaylar.csv dosyasında.</p>
<table class="t xs"><thead><tr><th>#</th><th style="width:33%">Firma · ülke · tür</th><th style="width:6%">Sınıf</th><th style="width:21%">Önerilen Yalaz grubu <b class="hy">H</b></th><th>Sinyal (tarihli)</th><th style="width:8%">Puan · güven</th></tr></thead><tbody>{cr}</tbody></table>
<p class="s">Hedef dışı bırakılan yerleşik kanallar (rakip marka distribütörü veya yerel üretici): GTS Group (Hempel), AkzoNobelGeo, PPG Caucasus, Caspian Paint Supply (Jotun), Polisan-Azərbaycan, FAB Boya, Beover.</p>
"""))

# ---------- 5 · sinyaller
ty = "".join(f"<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>" for a, b, c, d in SIG_TYPES)
crit = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td><td>{esc(z)}</td></tr>" for x, y, z in SIG_CRITERIA)
lvl = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td><td>{esc(z)}</td></tr>" for x, y, z in CONF_LEVELS)
card = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td></tr>" for x, y in SIG_CARD)
dlv = "".join(f"<li>{esc(x)}</li>" for x in SIG_DELIVERY)
P.append(page(5, "Sinyalleri nasıl değerlendiriyor ve Yalaz'a iletiyoruz", f"""
<p class="s"><b>Sinyal</b>, bir firmanın veya pazarın boya ihtiyacı olabileceğini gösteren tarihli ve kaynaklı bilgidir. Bir proje veya hareketin varlığını gösterir; <b>satın alma niyetinin kanıtı değildir</b>.</p>
<h3>1 · Hangi sinyalleri arıyoruz</h3>
<table class="t xs"><thead><tr><th style="width:13%">Tür</th><th style="width:28%">Örnek bilgi</th><th style="width:24%">Ne anlama gelir</th><th>Bu çalışmadan örnek</th></tr></thead><tbody>{ty}</tbody></table>
<h3>2 · Her sinyali 7 soruyla değerlendiriyoruz</h3>
<table class="t xs"><thead><tr><th style="width:13%">Kriter</th><th style="width:24%">Sorulan soru</th><th>Nasıl derecelendirilir</th></tr></thead><tbody>{crit}</tbody></table>
<div class="g2"><div><h3>3 · Güven düzeyi</h3><table class="t xs"><thead><tr><th>Düzey</th><th>Koşul</th><th>Örnek</th></tr></thead><tbody>{lvl}</tbody></table>
<h3>5 · Yalaz'a nasıl iletiyoruz</h3><ul class="qs xs">{dlv}</ul></div>
<div><h3>4 · Örnek sinyal kartı</h3><table class="t xs card">{card}</table></div></div>
"""))

# ---------- 6 · lead sonrası ve yanıtlar
st = "".join(f"<tr><td>{x}</td><td><b>{esc(y)}</b></td><td>{esc(z)}</td><td>{esc(w)}</td><td>{esc(v)}</td></tr>" for x, y, z, w, v in LEAD_STEPS)
rs = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td><td>{esc(z)}</td><td>{esc(v)}</td></tr>" for x, y, z, v in RESPONSES)
P.append(page(6, "Lead bulunduktan sonra: incelenen adımlar ve yanıt yönetimi", f"""
<table class="t xs"><thead><tr><th>#</th><th style="width:14%">Adım</th><th style="width:40%">Ne inceleniyor</th><th>Çıktı</th><th style="width:15%">Sorumlu / onay</th></tr></thead><tbody>{st}</tbody></table>
<h3>Gelen yanıtlar nasıl ele alınıyor</h3>
<table class="t xs"><thead><tr><th style="width:17%">Yanıt türü</th><th style="width:27%">Neye bakılıyor</th><th>Sonraki adım</th><th style="width:15%">Karar / onay</th></tr></thead><tbody>{rs}</tbody></table>
<p class="s"><b>Onay ilkesi:</b> Müşteriye giden her mesaj, teknik cevap, fiyat, MOQ, termin, belge ve sertifika bilgisi Yalaz onayından geçer. CallypsoTech tahmini bilgi üretmez; eksik bilgi "Yalaz'a sorulacak" olarak işaretlenir.</p>
<p class="s"><b>Araç:</b> CallypsoTech Export Agent demosu kurgusal veriyle çalışıyor (Atlas Office Furniture); gerçek araştırma yapmıyor, e-posta göndermiyor, ERP'ye bağlı değil. Yalaz için ürün grubu filtreleri, sinyal/uyum puanı, TDS/SDS ve numune talep tipleri ile teknik servis yönlendirmesi uyarlanmalı.</p>
<p class="s"><b>Pilot önerisi <b class="hy">H</b>:</b> 1 pazar × 1 ürün grubu (ör. Gürcistan × epoksi zemin uygulayıcıları); hedefler Yalaz ile belirlenir. Ölçülecekler: doğrulanmış aday sayısı, doğru karar verici oranı, sinyalli firma sayısı, yanıt ve olumlu yanıt sayısı, katalog/TDS/numune/teklif talepleri, zamanında takip oranı, fırsata dönüşüm.</p>
"""))

CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font:9.4pt/1.42 Inter,'Segoe UI',Roboto,Arial,sans-serif;color:#1f1a18}
.pg{width:210mm;height:297mm;padding:11mm 13mm 15mm;position:relative;overflow:hidden;page-break-after:always}
.top{display:flex;justify-content:space-between;font-size:7.5pt;color:#6b5f5a;border-bottom:1px solid #eadfda;padding-bottom:4px;margin-bottom:9px}
.foot{position:absolute;left:13mm;right:13mm;bottom:7mm;font-size:7pt;color:#6b5f5a;border-top:1px solid #eadfda;padding-top:4px}
h1{font-size:20pt;line-height:1.2;margin:4px 0 8px}h2{font-size:14pt;margin:0 0 6px;color:#b4321f}h3{font-size:10.3pt;margin:9px 0 4px}h4{margin:0 0 4px;font-size:9.6pt}
.cover{background:linear-gradient(135deg,#2a1414,#b4321f 70%,#d9822b);color:#fff;border-radius:10px;padding:15px 18px;margin-bottom:6px}.eye{text-transform:uppercase;letter-spacing:.08em;font-size:7.5pt;opacity:.85;margin:0}.lead{margin:0;opacity:.94}
.obs{margin:4px 0;padding-left:17px}.obs li{margin-bottom:4px}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:8px 0}.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:6px 0}
.box,.mk{border:1px solid #eadfda;border-radius:8px;padding:7px 10px;background:#fcf9f7}.box p{margin:0}.mk{margin:6px 0}.mk p{margin:3px 0 0}
.mh{display:flex;align-items:center;gap:7px}.rk{background:#b4321f;color:#fff;border-radius:50%;width:18px;height:18px;display:inline-flex;align-items:center;justify-content:center;font-size:8.5pt;font-weight:700}
.note{background:#fff6e6;border-left:3px solid #d9822b;padding:6px 9px;border-radius:4px;margin:8px 0}
.s,small{font-size:8.2pt;color:#43393a}
table.t{border-collapse:collapse;width:100%;margin:5px 0}.t th,.t td{border-bottom:1px solid #eee4df;padding:4px 5px;text-align:left;vertical-align:top}.t th{background:#f7ece7;font-size:8pt}
.t.sm{font-size:8pt;line-height:1.3}.t.xs{font-size:7.5pt;line-height:1.28}.t.xs td{padding:2.5px 4px}.t .s{font-size:7pt}
.c{text-align:center}.sc{font-weight:700;text-align:center}.s5,.s4{color:#17663a}.s3{color:#7a5a00}.s2,.s1{color:#8a2a2a}
.card td:first-child{width:30%;background:#fcf6f3}
.qs{padding-left:16px;margin:3px 0}.qs.two{columns:2;column-gap:18px}.qs li{margin-bottom:3px}.qs.xs{font-size:7.6pt;line-height:1.3;color:#43393a}.qs.xs li{margin-bottom:2px}
b.ok,b.cl,b.hy,b.q{font-size:7pt;padding:0 4px;border-radius:6px}.ok{background:#dff3e6;color:#17663a}.cl{background:#e6eefb;color:#234d91}.hy{background:#f3e9fb;color:#6b2f91}.q{background:#fdebd9;color:#924b0a}
"""
H = f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
src = os.path.join(D, "site", "pdf.html")
open(src, "w", encoding="utf-8").write(H)
out = os.path.join(D, "site", PDF)
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://%s');
const o=await p.$$eval('.pg',ps=>ps.map((x,i)=>{const f=x.querySelector('.foot').getBoundingClientRect().top;const k=[...x.children].filter(c=>!c.classList.contains('foot'));const last=Math.max(...k.map(c=>c.getBoundingClientRect().bottom));return [i+1,Math.round(f-last)]}));
console.log(JSON.stringify(o));await p.pdf({path:'%s',format:'A4',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});await b.close()})();""" % (src, out)
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
print(r.stdout or r.stderr)
if os.environ.get("KEEP") != "1":
    os.remove(src)
