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
    return f"""<section class="pg"><div class="top"><span>PechoM × Callypso · Uluslararası müşteri bulma örnek analizi</span><span>{n} / 6</span></div>
{('<h2>' + title + '</h2>') if title else ''}{body}
<div class="foot">Kontrol tarihi {CHECK} · Etiketler: <b class="ok">D</b> doğrulanmış · <b class="cl">B</b> şirket beyanı · <b class="hy">H</b> hipotez · <b class="q">T</b> PechoM teyidi · Kaynaklı tam sürüm: {URL}</div></section>"""


P = []
# ---------- 1
obs = "".join(f"<li><b>{esc(a)}</b> {esc(strip(b))}</li>" for a, b, _ in OBS)
P.append(page(1, "", f"""
<div class="cover"><p class="eye">Örnek çalışma · Aralık 2026</p>
<h1>PechoM için uluslararası müşteri bulma:<br>örnek pazar ve aday analizi</h1>
<p class="lead">PechoM'un resmî web sitesinde sunduğu hizmet ve çözümlere dayanan örnek ön analizdir. Hedef ülke, öncelikli hizmet ve kapasite bilgisi henüz PechoM'dan alınmadığından pazar ve aday önerileri <b>doğrulanacak hipotez</b>dir.</p></div>
<h3>Yönetici özeti · resmî kaynaklardan beş gözlem</h3><ol class="obs">{obs}</ol>
<div class="g3">
<div class="box"><h4>Örnek kapsam</h4><p>① Enerji: trafo/reaktör mantolama, kabin, bariyer + transformatör test odası<br>② Üretim hatları: pres atölyesi haritalandırma ve kabin</p></div>
<div class="box"><h4>Pazar hipotezleri</h4><p>1 Suudi Arabistan<br>2 Katar<br>3 İspanya<br><small>Kaynaklı sinyal yoğunluğuna göre; PechoM'un ticari önceliği değildir.</small></p></div>
<div class="box"><h4>Çıktılar</h4><p>15 kaynaklı şirket (12 alıcı adayı, 3 kanal/partner), tarihli sinyaller, 2 ilk temas taslağı, Callypso akış eşlemesi, 8 soru, pilot önerisi.</p></div></div>
<p class="note"><b>Yöntem:</b> resmî siteler, sektör yayınları ve kamuya açık kurumsal kaynaklar; Apify ile ~54 hedefli web araması. <b>Konşimento / Bill of Lading, gümrük veya sevkiyat kaydı kullanılmadı.</b> Apollo bu örnek turda sorgulanmadı; bu nedenle kişi adı/e-posta yok, yalnızca karar verici fonksiyonları verildi. Kamuya açık profil veya Apollo kaydı iletişim izni anlamına gelmez.</p>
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
P.append(page(5, "İlk temas örnekleri (taslak – PechoM onayı olmadan gönderilmez)", """
<div class="g2">
<div class="mail"><h4>A · Omterra Dammam (trafo OEM)</h4>
<p><b>Subject:</b> Low-noise transformers for the Saudi Energy framework – factory-applied acoustic jacketing</p>
<p>Dear [Name],</p><p>I read that Omterra signed a seven-year framework with Saudi Energy and is expanding the Dammam factory. Where specifications call for low-noise power transformers or reactors, noise treatment often has to be decided before manufacturing starts.</p>
<p>PechoM is an acoustic engineering company in Bursa, Türkiye. One of our approaches is acoustic jacketing: project-specific material combinations fixed to the tank surface, which can be applied at the factory where the transformer is built. We also design transformer test rooms and enclosures.</p>
<p>Would a short technical note comparing jacketing and enclosure options for your typical ratings be useful? I would be glad to send it, or to arrange a 20-minute call with our engineering team.</p><p>Best regards,<br>[Name] · PechoM</p></div>
<div class="mail"><h4>B · Elsewedy Cables Qatar (EPC)</h4>
<p><b>Subject:</b> Semaisma-8 400 kV – noise assessment at design stage</p>
<p>Dear [Name],</p><p>Congratulations on the Semaisma-8 400 kV super substation award from KAHRAMAA. As new residential areas grow around Semaisma, noise at the site boundary may become a design topic.</p>
<p>PechoM provides acoustic measurement, design and supervision for substations, including transformer enclosures and noise barriers, and has delivered transformer enclosure work in Doha [reference to be used only with permission].</p>
<p>If noise criteria are part of the project specification, would a short needs-assessment call with your design team be helpful? We can also share our technical approach in writing first.</p><p>Best regards,<br>[Name] · PechoM</p></div></div>
<p class="note">Taslaklarda kaynaksız ses düşümü, maliyet, garanti, termin, sertifika veya fiyat iddiası yoktur. Doha, Fagor, Schuler gibi vakaların ve referans logolarının kullanımı için PechoM onayı gerekir. Hedef pazar dilinde (Arapça/İspanyolca) versiyon PechoM tercihine göre eklenebilir.</p>
<h3>Olumlu yanıt sonrası gereken bilgiler</h3>
<div class="chips"><span>Saha / ekipman kapsamı</span><span>Başlangıç ölçümü ve gürültü kriterleri</span><span>Hedef performans ve ölçüm noktası</span><span>Çizim / veri paylaşımı</span><span>Saha ziyareti ve erişim</span><span>Proje takvimi</span><span>Teknik standartlar</span><span>Sorumluluk sınırları</span><span>Montaj / yerel partner</span><span>Kabul testi</span><span>Garanti</span><span>Teklif ve sözleşme koşulları</span></div>
<h3>Satın alma / proje sinyalleri – öne çıkanlar</h3>
<table class="t xs"><tbody>
<tr><td>30.11.2026</td><td>Omterra – Saudi Energy 7 yıllık ~1,4 milyar € çerçeve + Dammam fabrika genişlemesi (~140 milyon €)</td><td>yüksek</td></tr>
<tr><td>26.11.2026</td><td>KAHRAMAA – 10 yükleniciyle >QAR 3 milyar şebeke sözleşmesi; 2026 planında 198 ihale</td><td>orta-yüksek</td></tr>
<tr><td>Kas 2026</td><td>Elsewedy Cables Qatar – Semaisma-8 400 kV, işe başlama Aralık 2026</td><td>orta</td></tr>
<tr><td>30.09.2026</td><td>Mercedes-Benz Vitoria – 181 milyon € esnek üretim dönüşümü (akustik kapsam belirsiz)</td><td>orta</td></tr>
<tr><td>24.08.2026</td><td>alfanar – Expo 2030 Riyadh trafo merkezi sözleşmesi</td><td>orta</td></tr>
<tr><td>Mayıs 2026</td><td>Olumsuz: Renault İspanya yeni projeleri durdurdu; Gestamp İspanya dışı büyümeye odaklı</td><td>yüksek</td></tr>
</tbody></table>
<p class="s">Sinyaller yatırım/proje varlığını gösterir; akustik çözüm satın alma niyetinin kanıtı değildir.</p>
"""))

# ---------- 6
flow = [("Şirket araştırması", "Önceden tanımlı kurgusal adayları filtreler", "Apollo + web araştırma; OEM/şebeke/EPC/tesis filtreleri"),
        ("Kaynak ve sinyal kaydı", "Yok", "Kaynak URL, yayın ve kontrol tarihi alanları"),
        ("İnsan onaylı ilk temas", "Var (Onaylar ekranı)", "PechoM şablonu + referans izni kontrolü"),
        ("Talep sınıflandırma, eksik bilgi", "Kısmi (ürün siparişi örneği)", "Proje talebi tipleri, akustik veri kontrol listesi, mühendis onayı"),
        ("Teklif desteği", "Katalog fiyatıyla hesap", "Proje kapsamı; fiyat/termin yalnızca PechoM girişiyle"),
        ("Takip ve fırsat aşaması", "Yanıtsız teklif takibi (demo)", "Toplantı/saha ziyareti tetikleyicileri, CRM entegrasyonu")]
fr = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in flow)
qs = ["Örnek çalışmada öncelik verilecek çözüm alanı hangisi?", "Haberlerdeki Katar, İspanya, İtalya, Danimarka, Kore dışında hedef veya kapsam dışı ülkeler?",
      "Öncelikli kanal: son kullanıcı, OEM, EPC mi, yerel partner mi?", "Yurt dışında hangi adımlar sunulabilir: uzaktan mühendislik, yerinde ölçüm, üretim, montaj, süpervizörlük, servis?",
      "Hangi referans/vaka ve teknik dokümanlar dış pazarda paylaşılabilir?", "Omterra, Schuler, Hitachi Energy ilişkilerinin hesap sahibi kim; başka birimlere temas uygun mu?",
      "Fırsat, teklif ve takipler bugün nasıl yönetiliyor (CRM/e-posta/tablo)?", "Bu çalışmanın faydalı olduğunu gösterecek çıktı ne olur?"]
ql = "".join(f"<li>{esc(q)}</li>" for q in qs)
P.append(page(6, "Callypso akışı, ilk görüşme soruları ve pilot önerisi", f"""
<p class="s"><b>Demo durumu</b> <b class="ok">D</b>: Callypso Export Agent demosu kurgusal bir şirket (Atlas Office Furniture) ve kurgusal verilerle çalışır; gerçek yapay zekâ modeline bağlı değildir, gerçek müşteri araştırması, CRM entegrasyonu, teknik teklif veya e-posta gönderimi yapmaz. Akışı göstermek içindir.</p>
<table class="t xs"><thead><tr><th style="width:24%">PechoM için adım</th><th style="width:30%">Demoda bugün</th><th>Gereken uyarlama / entegrasyon</th></tr></thead><tbody>{fr}</tbody></table>
<p class="s"><b>İnsan onayı korunur:</b> müşteriye giden her mesaj, teknik çözüm, performans/garanti beyanı, fiyat, kapsam, termin, partner taahhüdü ve sözleşme öncesi tüm adımlar.</p>
<div class="g2"><div><h3>İlk görüşme için 8 soru</h3><ol class="qs">{ql}</ol></div>
<div><h3>Sınırlı pilot önerisi <b class="hy">H</b></h3><p class="s">Kapsam: 1 pazar × 1 çözüm (ör. Suudi Arabistan × trafo OEM/EPC). Süre ve hedefler PechoM'un kapasitesi öğrenildikten sonra birlikte belirlenir; toplantı/gelir hedefi uydurulmamıştır.</p>
<ul class="qs"><li>Kaynakları doğrulanmış aday şirket sayısı</li><li>Doğru karar verici fonksiyonunun bulunma oranı</li><li>Kaynakla doğrulanmış sinyali olan firma sayısı</li><li>İnsan onayından geçen taslak sayısı</li><li>Yanıt, teknik toplantı, saha ziyareti, proje talebi sayısı</li><li>Bilgi eksikliği nedeniyle bekleyen fırsatların görünürlüğü</li><li>Takiplerin zamanında yapılma oranı</li></ul></div></div>
<p class="note"><b>Konşimento sorusu gündeme gelirse:</b> örnek analizde konşimento/sevkiyat kayıtları kullanılmıyor; şirketler, profesyonel karar vericiler ve kamuya açık proje sinyalleri Apollo ve açık kurumsal kaynaklarla araştırılıyor.</p>
<p class="s"><b>Temel kaynaklar:</b> pechom.com.tr (yetenek, çözüm, referans ve haber sayfaları) · transformer-magazine.com (Omterra 30.11.2026; Pechom 18.05.2026) · km.qa (KAHRAMAA 24.06.2026) · ourfuturewaterintelligence.com (KAHRAMAA planı) · saudigulfprojects.com (Elsewedy, WESCOSA) · ceermotors.com · europapress.es (Mercedes Vitoria) · callypsoagent-callypso-export-agent.vercel.app. 61 kaynağın tam listesi, yayın ve kontrol tarihleriyle: {URL}#s14</p>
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
.qs{padding-left:16px;margin:3px 0}.qs li{margin-bottom:3px}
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
