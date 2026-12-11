# -*- coding: utf-8 -*-
"""6 sayfalık A4 PDF özeti üretir:  python3 build_pdf.py  → site/PechoM_Callypso_Ornek_Analiz.pdf"""
import html, os, re, subprocess, json
from data import *

D = os.path.dirname(os.path.abspath(__file__))
esc = html.escape
strip = lambda s: re.sub(r"<[^>]+>", "", s)
short = lambda s, n: s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"
URL = "https://pechom-callypso.vercel.app/"


def page(n, title, body):
    return f"""<section class="pg"><div class="top"><span>PechoM × CallypsoTech · Uluslararası müşteri bulma örnek analizi</span><span>{n} / 6</span></div>
{('<h2>' + title + '</h2>') if title else ''}{body}
<div class="foot">Kontrol tarihi {CHECK} · Etiketler: <b class="ok">D</b> doğrulanmış · <b class="cl">B</b> şirket beyanı · <b class="hy">H</b> hipotez · <b class="q">T</b> PechoM teyidi · Kaynaklı tam sürüm: {URL}</div></section>"""


P = []
# ---------- 1
obs = "".join(f"<li><b>{esc(a)}</b> {esc(strip(b))}</li>" for a, b, _ in OBS)
P.append(page(1, "", f"""
<div class="cover"><p class="eye">Örnek çalışma · Aralık 2026</p>
<h1>PechoM için uluslararası müşteri bulma:<br>örnek pazar ve aday analizi</h1>
<p class="lead">PechoM'un resmî web sitesinde sunduğu hizmet ve çözümlere dayanan örnek ön analizdir. Hedef ülke, öncelikli hizmet ve kapasite bilgisi henüz PechoM'dan alınmadığından pazar ve aday önerileri <b>doğrulanacak hipotez</b>dir.</p></div>
<h3>Yönetici özeti · PechoM hakkında 5 tespit</h3><ol class="obs">{obs}</ol>
<div class="g3">
<div class="box"><h4>Örnek kapsam</h4><p>① Enerji: trafo/reaktör mantolama, kabin, bariyer + transformatör test odası<br>② Üretim hatları: pres atölyesi haritalandırma ve kabin</p></div>
<div class="box"><h4>Pazar hipotezleri</h4><p>1 Suudi Arabistan<br>2 Katar<br>3 İspanya<br><small>Kaynaklı sinyal yoğunluğuna göre; PechoM'un ticari önceliği değildir.</small></p></div>
<div class="box"><h4>Çıktılar</h4><p>15 aday şirket (12 alıcı, 3 kanal/partner), sinyal değerlendirme yöntemi, lead sonrası adımlar ve yanıt yönetimi, pilot önerisi.</p></div></div>
<h3>Öne çıkan 3 fırsat</h3>
<table class="t sm"><thead><tr><th style="width:28%">Şirket</th><th>Neden şimdi?</th><th style="width:24%">PechoM çözümü</th></tr></thead><tbody>
<tr><td><b>Omterra (eski Siemens Energy)</b><br><span class="s">Suudi Arabistan · trafo üreticisi</span></td><td>Kasım 2026'da Saudi Energy ile 7 yıllık trafo tedarik anlaşması imzaladı; Dammam fabrikasını büyütüyor.</td><td>Fabrikada uygulanan mantolama, test odası</td></tr>
<tr><td><b>Elsewedy Cables Qatar</b><br><span class="s">Katar · trafo merkezi yüklenicisi</span></td><td>Konut alanları büyüyen Semaisma'da 400 kV trafo merkezi işine Aralık 2026'da başlıyor.</td><td>Trafo kabini / gürültü bariyeri, ölçüm</td></tr>
<tr><td><b>CEER Motors</b><br><span class="s">Suudi Arabistan · otomotiv</span></td><td>Yeni fabrikasına Schuler tam otomatik pres atölyesi kuruluyor; ilk araçların tanıtımı Eylül 2026 için duyurulmuştu.</td><td>Pres kabini, gürültü haritalandırma</td></tr>
</tbody></table>
<p class="s">Bunlar satın alma niyeti değil, tarihli ve kaynaklı yatırım sinyalleridir; ihtiyaç ilk temasta doğrulanır.</p>
<p class="note"><b>Yöntem:</b> Resmî siteler, sektör yayınları ve açık kaynaklar taranarak hazırlandı. Konşimento veya gümrük verisi kullanılmadı. Bu örnekte kişi adı/e-posta yer almıyor; yalnızca hangi rollere ulaşılması gerektiği belirtildi.</p>
"""))

# ---------- 2
rows = "".join(f"<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td>{d}</td><td>{esc(e)}</td></tr>" for a, b, c, d, e, k in PROFILE)
P.append(page(2, "PechoM'un doğrulanmış hizmet / çözüm profili", f"""
<p class="s">Kaynak: pechom.com.tr ilgili yetenek ve çözüm sayfaları <b class="cl">B</b>. Performans ve garanti ifadeleri şirket beyanıdır, bağımsız doğrulanmamıştır.</p>
<table class="t"><thead><tr><th style="width:17%">Hizmet / çözüm</th><th style="width:24%">Hedeflenen problem</th><th>Kaynakta görülen PechoM rolü</th><th style="width:17%">Alıcı türü</th></tr></thead><tbody>{rows}</tbody></table>
<p class="s">İş modeli <b class="hy">H</b>: projelerde ölçüm → analiz/tasarım → mekanik tasarım → üretim → montaj/süpervizörlük → son ölçüm zinciri birlikte sunuluyor (Doha, Fagor haberleri). Üretim beyanı akustik panel, cam, ses kontrol sistemleri ve kabinlerle sınırlı. Referanslar sayfasındaki 25 logo ilişki niteliği belirtilmediğinden müşteri kanıtı olarak kullanılmadı. Akustik Ölçüm sayfasındaki "ISO 10524-2" atfı (muhtemelen ISO 10534-2) teyit edilmeli.</p>
"""))

# ---------- 3
seg = "".join(f"<tr><td>{esc(a)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>" for a, b, c, d in SEGMENTS)
mk = ""
for m in MARKETS:
    why = "".join(f"<li>{esc(t)}</li>" for t, _ in m["why"][:2])
    mk += f"""<div class="mk"><div class="mh"><span class="rk">{m['rank']}</span><b>{m['name']}</b><span class="s"> · {m['areas']} · güven: {m['conf']}</span></div><ul>{why}</ul><p class="s"><b>Risk:</b> {esc(m['risk'])} <b>Doğrulanacak:</b> tedarikçi kaydı, yerel gereklilikler, saha/montaj modeli.</p></div>"""
P.append(page(3, "Segmentler, seçilen kapsam ve pazar hipotezleri", f"""
<table class="t sm"><thead><tr><th style="width:22%">Çözüm</th><th style="width:25%">Segment</th><th>Olası karar verici fonksiyonları <b class="hy">H</b></th></tr></thead><tbody>{seg}</tbody></table>
<div class="g2"><div class="box"><h4>① Enerji neden?</h4><p>En güçlü yurt dışı iz (Doha 2×275 MVA trafo kabini 2025, Energinet ölçümleri), Transformer Magazine Mayıs 2026 görünürlüğü; mantolama trafonun üretildiği fabrikada uygulanabildiği için OEM'lerle net satın alma bağlamı.</p></div>
<div class="box"><h4>② Pres atölyeleri neden?</h4><p>Tekrarlanan pres kabini projeleri (Fagor 2026, İtalya 2021, Schuler presleri 2021, Ford Otosan 2024); pres OEM'leri kanal olabilir; haritalandırma düşük eşikli giriş.</p></div></div>
{mk}
"""))

# ---------- 4
cr = ""
for i, c in enumerate(CANDS, 1):
    cr += f"""<tr><td>{i}</td><td><b>{esc(c['n'])}</b><br><span class="s">{esc(c['c'].split(' /')[0].split(' (')[0])} · {esc(c['t'])}</span></td><td>{esc(short(strip(c['sig']),110))}</td><td>{esc(short(strip(c['fit']).split(';')[0],80))}</td><td class="sc s{c['score']}">{c['score']}<br><span class="s">{esc(c['conf'].split(' (')[0])}</span></td></tr>"""
P.append(page(4, "Potansiyel müşteri ve partner örnekleri (15)", f"""
<p class="s">Analizle desteklenen aday/partner örnekleridir; PechoM müşterisi veya kesin alıcı değildir. Puan = çözüm uyumu + sinyal güncelliği + erişilebilirlik. Kaynaklar web sürümünde ve adaylar.csv'de.</p>
<table class="t xs"><thead><tr><th>#</th><th style="width:35%">Şirket · tür</th><th style="width:29%">Güncel sinyal (tarihli)</th><th>PechoM eşleşmesi <b class="hy">H</b></th><th>Puan · güven</th></tr></thead><tbody>{cr}</tbody></table>
<p class="s">Hitachi Energy, GE Vernova, Hyundai Electric, BEST, SGB-SMIT mevcut ilişki sayıldı; Omterra/Schuler ilişki kapsamı <b class="q">T</b>.</p>
"""))

# ---------- 5
crit = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td><td>{esc(z)}</td></tr>" for x, y, z in SIG_CRITERIA)
lvl = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td><td>{esc(z)}</td></tr>" for x, y, z in CONF_LEVELS)
card = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(y)}</td></tr>" for x, y in SIG_CARD)
dlv = "".join(f"<li>{esc(x)}</li>" for x in SIG_DELIVERY)
P.append(page(5, "Sinyalleri nasıl değerlendiriyor ve iletiyoruz", f"""
<p class="s">Sinyal = şirkete özgü, tarihli ve kaynaklı yatırım/proje bilgisi. Yatırım veya proje varlığını gösterir; <b>akustik çözüm satın alma niyetinin kanıtı değildir</b>.</p>
<table class="t xs"><thead><tr><th style="width:16%">Kriter</th><th style="width:24%">Sorulan soru</th><th>Nasıl derecelendirilir</th></tr></thead><tbody>{crit}</tbody></table>
<div class="g2"><div><h3>Güven düzeyleri</h3><table class="t xs"><thead><tr><th>Düzey</th><th>Koşul</th><th>Örnek</th></tr></thead><tbody>{lvl}</tbody></table>
<h3>PechoM'a iletim</h3><ul class="qs s">{dlv}</ul></div>
<div><h3>Örnek sinyal kartı</h3><table class="t xs card">{card}</table></div></div>
<h3>Bu çalışmada öne çıkan sinyaller</h3>
<table class="t xs"><thead><tr><th>Tarih</th><th>Sinyal</th><th>Kaynak türü</th><th>Güven</th></tr></thead><tbody>
<tr><td>30.11.2026</td><td>Omterra – Saudi Energy 7 yıllık ~1,4 milyar € çerçeve + Dammam fabrika genişlemesi (~140 milyon €)</td><td>B · sektör yayını</td><td>yüksek</td></tr>
<tr><td>26.11.2026</td><td>KAHRAMAA – 10 yükleniciyle >QAR 3 milyar şebeke sözleşmesi; 2026 planında 198 ihale</td><td>B</td><td>orta-yüksek</td></tr>
<tr><td>24.06.2026</td><td>KAHRAMAA – batı bölgesi QAR 2,2 milyar sözleşmeler (Voltage Eng., L&amp;T vb.)</td><td>A · resmî duyuru</td><td>yüksek</td></tr>
<tr><td>Kas 2026</td><td>Elsewedy Cables Qatar – Semaisma-8 400 kV, işe başlama Aralık 2026</td><td>B</td><td>orta</td></tr>
<tr><td>30.09.2026</td><td>Mercedes-Benz Vitoria – 181 milyon € esnek üretim dönüşümü (akustik kapsam belirsiz)</td><td>B</td><td>orta</td></tr>
<tr><td>24.08.2026</td><td>alfanar – Expo 2030 Riyadh trafo merkezi sözleşmesi</td><td>B · yalnız başlık</td><td>orta</td></tr>
<tr><td>Mayıs 2026</td><td>Karşı sinyal: Renault İspanya yeni projeleri durdurdu; Gestamp İspanya dışı büyümeye odaklı</td><td>B</td><td>yüksek</td></tr>
</tbody></table>
"""))

# ---------- 6
st = "".join(f"<tr><td>{x}</td><td><b>{esc(y)}</b></td><td>{esc(z)}</td><td>{esc(w)}</td><td>{esc(v)}</td></tr>" for x, y, z, w, v in LEAD_STEPS)
rs = "".join(f"<tr><td><b>{esc(x)}</b></td><td>{esc(z)}</td><td>{esc(w)}</td><td>{esc(v)}</td></tr>" for x, y, z, w, v in RESPONSES)
P.append(page(6, "Lead bulunduktan sonra: incelenen adımlar ve yanıt yönetimi", f"""
<table class="t xs"><thead><tr><th>#</th><th style="width:15%">Adım</th><th style="width:38%">Ne inceleniyor</th><th>Çıktı</th><th style="width:14%">Sorumlu / onay</th></tr></thead><tbody>{st}</tbody></table>
<h3>Gelen yanıtlar nasıl ele alınıyor</h3>
<table class="t xs"><thead><tr><th style="width:17%">Yanıt türü</th><th style="width:31%">Nasıl değerlendiriliyor</th><th>Sonraki adım</th><th style="width:14%">Karar / onay</th></tr></thead><tbody>{rs}</tbody></table>
<p class="s"><b>Araç:</b> Bu akış CallypsoTech'in ihracat satış akışıdır; Callypso Export Agent demosu kurgusal veriyle (Atlas Office Furniture) çalışır, gerçek e-posta göndermez ve CRM'e bağlı değildir. PechoM için kaynak/sinyal kaydı, proje tipi talepler ve mühendis onay adımı uyarlanır. Müşteriye giden her mesaj, teknik cevap, fiyat, kapsam, termin ve garanti beyanı PechoM onayından geçer.</p>
<p class="s"><b>Pilot önerisi <b class="hy">H</b>:</b> 1 pazar × 1 çözüm (ör. Suudi Arabistan × trafo OEM/EPC); hedefler PechoM ile belirlenir. Göstergeler: doğrulanmış aday sayısı, doğru karar verici oranı, sinyalli firma sayısı, onaylı taslak sayısı, yanıt / teknik toplantı / saha ziyareti / proje talebi sayısı, bekleyen fırsat görünürlüğü, zamanında takip oranı.</p>
"""))

CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font:9.4pt/1.42 Inter,'Segoe UI',Roboto,Arial,sans-serif;color:#14202b}
.pg{width:210mm;height:297mm;padding:11mm 13mm 15mm;position:relative;overflow:hidden;page-break-after:always}
.top{display:flex;justify-content:space-between;font-size:7.5pt;color:#5d6b78;border-bottom:1px solid #dfe3e0;padding-bottom:4px;margin-bottom:9px}
.foot{position:absolute;left:14mm;right:14mm;bottom:7mm;font-size:7pt;color:#5d6b78;border-top:1px solid #dfe3e0;padding-top:4px}
h1{font-size:21pt;line-height:1.2;margin:4px 0 8px}h2{font-size:14pt;margin:0 0 8px;color:#0f6e63}h3{font-size:10.5pt;margin:10px 0 5px}h4{margin:0 0 4px;font-size:9.6pt}
.cover{background:linear-gradient(135deg,#0d2a33,#0f6e63);color:#fff;border-radius:10px;padding:16px 18px;margin-bottom:6px}.eye{text-transform:uppercase;letter-spacing:.08em;font-size:7.5pt;opacity:.8;margin:0}.lead{margin:0;opacity:.93}
.obs{margin:4px 0;padding-left:17px}.obs li{margin-bottom:5px}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:8px 0}.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}
.box,.mail,.mk{border:1px solid #dfe3e0;border-radius:8px;padding:8px 10px;background:#fafbfa}.box p{margin:0}.mk{margin:6px 0}.mk ul{margin:3px 0;padding-left:15px}
.mh{display:flex;align-items:center;gap:7px}.rk{background:#0f6e63;color:#fff;border-radius:50%;width:18px;height:18px;display:inline-flex;align-items:center;justify-content:center;font-size:8.5pt;font-weight:700}
.note{background:#fff8e8;border-left:3px solid #e0a100;padding:6px 9px;border-radius:4px;margin:8px 0}
.s,small{font-size:8.3pt;color:#3c4954}
table.t{border-collapse:collapse;width:100%;margin:6px 0}.t th,.t td{border-bottom:1px solid #e3e7e4;padding:4px 5px;text-align:left;vertical-align:top}.t th{background:#eef2f0;font-size:8pt}
.t.sm{font-size:8pt;line-height:1.3}.t.xs{font-size:7.5pt;line-height:1.3}.t.xs td{padding:2.5px 4px}
.sc{font-weight:700;text-align:center}.s5,.s4{color:#17663a}.s3{color:#7a5a00}.s2{color:#8a2a2a}
.mail{font-size:8.5pt}.mail p{margin:4px 0}
.chips{display:flex;flex-wrap:wrap;gap:4px}.chips span{border:1px solid #dfe3e0;border-radius:10px;padding:1px 7px;font-size:8pt}
.qs{padding-left:16px;margin:3px 0}.qs.two{columns:2;column-gap:18px}.qs li{margin-bottom:3px}
b.ok,b.cl,b.hy,b.q{font-size:7pt;padding:0 4px;border-radius:6px}.ok{background:#dff3e6;color:#17663a}.cl{background:#e6eefb;color:#234d91}.hy{background:#f3e9fb;color:#6b2f91}.q{background:#fdebd9;color:#924b0a}
"""
H = f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
src = os.path.join(D, "site", "pdf.html")
open(src, "w", encoding="utf-8").write(H)
out = os.path.join(D, "site", "PechoM_Callypso_Ornek_Analiz.pdf")
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://%s');
const o=await p.$$eval('.pg',ps=>ps.map((x,i)=>{const f=x.querySelector('.foot').getBoundingClientRect().top;const k=[...x.children].filter(c=>!c.classList.contains('foot'));const last=Math.max(...k.map(c=>c.getBoundingClientRect().bottom));return [i+1,Math.round(f-last)]}));
console.log(JSON.stringify(o));await p.pdf({path:'%s',format:'A4',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});await b.close()})();""" % (src, out)
print(subprocess.run(["node", "-e", js], capture_output=True, text=True).stdout or "err")
os.remove(src)
