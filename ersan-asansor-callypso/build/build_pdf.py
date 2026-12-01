"""Ersan Asansör × Callypso — 6 sayfalık yatay PDF üretimi.
Kullanım: python3 build/build_pdf.py  (Playwright/Chromium ile HTML -> PDF)
"""
import json, html, pathlib, subprocess, base64

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "build/data.json").read_text())
URL = "https://ersan-asansor-callypso.vercel.app/"
QR = base64.b64encode((ROOT / "build/qr.svg").read_bytes()).decode()
e = html.escape
C = {c["id"]: c for c in D["companies"]}
TYPES = {"inst": "Çok markalı satış–montaj–servis", "dist": "Tek marka distribütörü", "gc": "Genel yüklenici / geliştirici", "pm": "Proje yönetimi"}
TOTAL = 6

def short(u):
    return u.replace("https://", "").replace("http://", "").rstrip("/")

def foot(n):
    return f'<div class="foot"><span>Ersan Asansör × Callypso · Örnek çalışma · Aralık 2026</span><a href="{URL}">{short(URL)}</a><span>{n} / {TOTAL}</span></div>'

def page(n, kicker, title, body, cls=""):
    return f'''<section class="pg {cls}"><div class="rail"></div><header><div class="fl">{n:02d}</div><div><div class="k">{kicker}</div><h2>{title}</h2></div></header>{body}{foot(n)}</section>'''

mkt_rows = "".join(
    f'<tr class="{"hl" if m["country"]=="Azerbaycan" else ""}"><td><a href="{m["src"]}">{e(m["country"])}</a></td>'
    f'<td class="n">{("%.1f" % m["y2023"]).replace(".", ",") if m["y2023"] is not None else "—"}</td>'
    f'<td class="n">{("%.1f" % m["y2024"]).replace(".", ",") if m["y2024"] is not None else "—"}</td>'
    f'<td>{e(m["trShare2024"])}</td><td>{e(m["ersanRef"])}</td></tr>' for m in D["market"])

top = ["tsgroup", "azpride", "evolift", "kindef", "perlit"]
co_cards = "".join(f'''<div class="co"><div class="coh"><b>{e(C[i]["name"])}</b><span class="tag fit">{e(C[i]["fit"])} uyum</span></div>
<div class="meta">{e(C[i]["city"])} · {e(TYPES[C[i]["type"]])} · <a href="{C[i]["web"]}">{e(short(C[i]["web"]))}</a></div>
<p>{e(C[i]["activity"])}</p>
<dl><dt>Ersan eşleşmesi</dt><dd>{e(C[i]["match"])}</dd><dt>Karar verici</dt><dd>{e(C[i]["dm"])}</dd><dt>Kaynak</dt><dd><a href="{C[i]["src"]}">{e(short(C[i]["src"])[:46])}</a></dd></dl></div>''' for i in top)

n_total = len(D["companies"]); n_a = sum(1 for c in D["companies"] if c["rel"] == "A")

MAIL = """Dear Director,

I came across TS Group's website and saw that you sell, install and service lifts, escalators and travelators in Baku, working with equipment from several countries, including Türkiye. Projects such as Dəniz Mall and Bakıxanov Mall are listed among your references.

I am writing on behalf of Ersan Asansör, an Istanbul-based company that designs, manufactures and installs electric and hydraulic lifts. Its published range includes hospital lifts (Class III) in 1,600–2,000–2,500 kg capacities, freight lifts from 630 to 2,000 kg, and 14 cabin designs. According to its company profile, Ersan has already delivered hospital, hotel and business-centre lifts in Azerbaijan.

If you have an upcoming hospital, hotel or commercial project where a hospital or freight lift package is needed, would it be useful to receive Ersan's technical sheets for comparison? If someone else at TS Group handles supplier evaluation, I would be grateful if you could point me to them.

Kind regards,
[Name Surname] — on behalf of Ersan Asansör"""

pages = []
# 1 Kapak
pages.append(f'''<section class="pg cover"><div class="shaft"></div>
<div class="cv">
  <div class="k">CallypsoTech · Aralık 2026</div>
  <h1>Ersan Asansör <span>×</span> Callypso</h1>
  <p class="sub">Yurt Dışı Müşteri Kazanımı İçin Örnek Çalışma</p>
  <div class="pill-row"><div><small>Önerilen başlangıç ülkesi</small><b>Azerbaycan</b></div><div><small>Ürün grubu</small><b>Hastane ve yük asansörleri</b></div><div><small>İş modeli</small><b>Proje bazlı tam sistem, yerel montaj ortağıyla</b></div></div>
  <p class="prep">Hazırlayan: <b>CallypsoTech</b> · Kadir Yiğitcan Durdağ'ın bilgisine</p>
</div>
<div class="qrbox"><img src="data:image/svg+xml;base64,{QR}" alt="QR"><div><small>Etkileşimli analiz ve tam firma listesi</small><a href="{URL}">{short(URL)}</a></div></div>
<div class="foot light"><span>Bu çalışma kamuya açık kaynaklara dayanır; satış veya sonuç garantisi içermez.</span><span></span><span>1 / {TOTAL}</span></div></section>''')

# 2 Ersan
pages.append(page(2, "Kaynak: ersanasansor.com", "Ersan'ı nasıl anladık?", f'''
<div class="g2">
 <div class="box"><h3>Sitede yayımlanan şirket bilgisi</h3><ul>
  <li>İstanbul Ümraniye; imalat ve depo alanı dahil <b>6.500 m²</b> kapalı alan.</li>
  <li>Her kapasitede <b>elektrikli ve hidrolik</b> asansörlerin tasarımı, imalatı, montajı, servisi ve bakımı; 25 yılı aşkın deneyim.</li>
  <li>Türkiye dışında <b>Azerbaycan, Türkmenistan, Ermenistan, Kongo, Meksika</b>'da hastane, otel ve iş merkezi asansörleri kurulduğu belirtiliyor.</li>
  <li>ISO 9001:2000, 95/16/EC ve Modül H beyanı <span class="tag chk">güncelliği teyit edilmeli</span></li>
  <li>Kalite belgeleri: TSE Hizmet Yeterlilik, sanayi sicil, tescil belgeleri.</li>
 </ul>
 <h3 style="margin-top:12px">İş modeli değerlendirmesi</h3>
 <table class="t"><tr><td><b>Proje bazlı tam sistem</b></td><td><span class="tag ok">Destekleniyor</span> tasarım–imalat–montaj + yurt dışı projeler</td></tr>
 <tr><td><b>Distribütörlük</b></td><td><span class="tag inf">İkinci aşama</span> sitede bayi yapısı bilgisi yok</td></tr>
 <tr><td><b>Ayrı kabin satışı</b></td><td><span class="tag chk">Kanıt yok</span> kabinler asansör seçeneği olarak sunuluyor</td></tr></table>
 </div>
 <div class="box"><h3>Ürün ve hizmet başlıkları</h3><table class="t">
  <tr><td>Hastane (hasta) asansörü</td><td><span class="tag ok">Doğrulandı</span> Sınıf III, 1600–2500 kg</td></tr>
  <tr><td>Yük asansörü</td><td><span class="tag ok">Doğrulandı</span> Sınıf IV, 630–2000 kg</td></tr>
  <tr><td>Servis / düşük yük asansörü</td><td><span class="tag ok">Doğrulandı</span> Sınıf V, 40–250 kg</td></tr>
  <tr><td>İnsan asansörleri</td><td><span class="tag ok">Doğrulandı</span> boyut tablosu</td></tr>
  <tr><td>Kabin modelleri ve kaplamalar</td><td><span class="tag ok">Doğrulandı</span> 14 model, düğme, granit, tavan</td></tr>
  <tr><td>Montaj, bakım, servis, modernizasyon</td><td><span class="tag ok">Doğrulandı</span></td></tr>
  <tr><td>Otel / iş merkezi asansörleri</td><td><span class="tag ok">Doğrulandı</span> referans metni</td></tr>
  <tr><td>Engelli asansörü, yürüyen merdiven</td><td><span class="tag inf">Kısmen</span> ürün sayfası yok</td></tr>
  <tr><td>Konut, yangın, araç, ağır yük</td><td><span class="tag chk">Doğrulanmadı</span> yalnızca sayfa başlığında</td></tr>
 </table>
 <p class="src">Kaynaklar: <a href="https://ersanasansor.com/hakkimizda/">Hakkımızda</a> · <a href="https://ersanasansor.com/teknik-ozellikler/">Teknik özellikler</a> · <a href="https://ersanasansor.com/kalite-belgeleri/">Kalite belgeleri</a> · <a href="https://ersanasansor.com/zeos/">Kabin modelleri</a></p></div>
</div>'''))

# 3 Pazar
pages.append(page(3, "Kaynak: UN Comtrade (HS 842810), resmi açıklamalar", "Pazar ve ürün fırsatı: Azerbaycan", f'''
<div class="g2 w">
 <div><table class="t data"><thead><tr><th>Aday ülke</th><th>İthalat 2023 (M$)</th><th>İthalat 2024 (M$)</th><th>Türkiye payı</th><th>Ersan referansı</th></tr></thead><tbody>{mkt_rows}</tbody></table>
 <p class="src">İthalatçı ülke beyanı, UN Comtrade; Gürcistan 2024 beyanı yok. Irak verisinde beyan tutarsızlığı var. Erişim: 01.12.2026</p>
 <div class="box" style="margin-top:10px"><h3>Neden Azerbaycan?</h3><ul>
  <li>Asansör ithalatı 2024'te <b>28,1 M$</b> (2023: 23,2 M$). Çin payı ~%79, Türkiye ~%7: Türk tedarikçiler için alan var.</li>
  <li>Ersan'ın sitesinde <b>yurt dışı referans ülkesi</b> olarak geçiyor; dil yakınlığı ve kısa lojistik.</li>
  <li>Tek markaya bağlı olmayan yerel <b>satış–montaj–servis</b> firmaları mevcut; montaj ve servisi onlar üstlenebilir.</li>
 </ul></div></div>
 <div><div class="box"><h3>Neden hastane ve yük asansörleri?</h3><ul>
  <li>Ersan sitesinde bu iki grubun <b>teknik tabloları</b> yayımlanmış; hastane asansörü yurt dışı referans metninde geçiyor.</li>
  <li>Sağlık Bakanlığı açıklamasına göre <a href="https://en.apa.az/social/azerbaijan-builds-150-bed-hospital-complex-on-46-hectares-in-jabrayil-photo-506090">Cəbrayıl'da 150 yataklı hastane</a> %55 tamamlandı; hizmete giriş 2028 planlı.</li>
  <li><a href="https://report.az/daxili-siyaset/agdam-rayon-merkezi-xestexanasinin-temeli-qoyulub">Ağdam'da 210 yataklı</a> bölge hastanesinin temeli atıldı.</li>
 </ul></div>
 <div class="box chkbox"><h3>Doğrulanması gerekenler</h3><ul>
  <li>Asansöre özel güncel teknik düzenleme, AZC işareti ve ithalat uygunluk belgesi (<a href="https://caspianlegalcenter.az/news/more/Regulation-of-technical-safety-of-goods-is-adopted">Teknik Düzenleme Kanunu, 2019</a>).</li>
  <li>İşletme denetimi ve tescilde yetkili kurum (FHN Sanayi Güvenliği Ajansı adı geçiyor).</li>
  <li>Büyük markaların (KONE, OTIS, Mitsubishi) resmi distribütörleri ve Türk rakipler pazarda.</li>
 </ul></div></div>
</div>'''))

# 4 Firmalar
pages.append(page(4, f"{n_total} aday incelendi · {n_a} tanesi firmanın kendi sitesinden doğrulandı", "Potansiyel müşteri örnekleri", f'''
<div class="cos">{co_cards}</div>
<p class="src">"Uyum" Callypso'nun eşleşme değerlendirmesidir; firmaların satın alma niyeti doğrulanmamıştır, kişi adı ve e-posta derlenmemiştir. Tam liste ve filtreler: <a href="{URL}#firmalar">{short(URL)}#firmalar</a></p>'''))

# 5 Örnek temas
pages.append(page(5, "Gerçek firma · taslak mesaj · gönderilmedi", "Örnek müşteri kazanımı: TS GROUP MMC", f'''
<div class="g2 m">
 <div><div class="box"><h3>Eşleşme gerekçesi</h3><ul>
  <li>Sitesinde <b>Almanya, Kore, Türkiye ve Çin</b> üretimi lift ve yürüyen merdiven sattığını ve kurduğunu yazıyor; tek markaya bağlı görünmüyor.</li>
  <li>Projelendirme, montaj, yedek parça ve eski asansör yenileme hizmeti var.</li>
  <li>Referanslar: Dəniz Mall, Grand Hayat, Bakıxanov Mall.</li>
  <li>Ersan tarafı: Sınıf III hasta asansörü (1600–2500 kg), yük asansörü (630–2000 kg), 14 kabin modeli.</li>
  <li>Hedef pozisyon: direktör / genel müdür → tedarik sorumlusu.</li>
 </ul><p class="src">Kaynak: <a href="https://tsservice.az/">tsservice.az</a> · <a href="https://tsservice.az/haqqimizda/">Haqqımızda</a></p></div>
 <div class="box chkbox"><h3>Taslakta bilinçli olarak yok</h3><ul><li>Sertifika, kapasite, teslim süresi veya fiyat iddiası</li><li>Daha önce görüşülmüş izlenimi</li><li>Satış veya sonuç vaadi</li></ul></div></div>
 <div class="mail"><div class="mbar">TASLAK · İngilizce ilk temas · gönderilmedi · Ersan onayı gerekir</div>
 <div class="mh"><b>Subject:</b> Hospital and freight lifts from Ersan Asansör (Istanbul) for your projects</div>
 <div class="mb">{e(MAIL)}</div></div>
</div>'''))

# 6 Pilot
pages.append(page(6, "Garanti edilmiş sonuç içermez", "Pilot ve sonraki adım", f'''
<div class="g3">
 <div class="box"><h3>Önerilen pilot · ~6 hafta</h3><ol>
  <li><b>Hafta 1:</b> Ersan'dan belge ve referans teyidi; kısa İngilizce/Rusça teknik föy.</li>
  <li><b>Hafta 1–2:</b> Aday listesinin derinleştirilmesi; çok markalı montaj firmaları ve sağlık yapısı yüklenicileri önceliği.</li>
  <li><b>Hafta 2–6:</b> Ersan onaylı kişiselleştirilmiş ilk mesaj + tek takip.</li>
  <li><b>Hafta 6 sonu:</b> Sonuç raporu; devam, değiştir veya durdur kararı.</li>
 </ol></div>
 <div class="box"><h3>Ölçülebilecek göstergeler</h3><ul>
  <li>Kaynakla doğrulanan nitelikli firma sayısı</li><li>Ersan'ın onayladığı mesaj sayısı</li><li>Yanıt oranı</li>
  <li>Nitelikli görüşme sayısı</li><li>Teknik doküman / teklif talebi sayısı</li><li>Belge, fiyat, teslim ve servis kaynaklı itirazlar</li></ul>
  <p class="src">Hedef sayı verilmemiştir; pilot sonunda gerçekleşen değerler raporlanır.</p></div>
 <div class="box chkbox"><h3>Ersan'dan teyit edilecekler</h3><ul>
  <li>Güncel ISO 9001 sertifikası (sitede 9001:2000)</li>
  <li>2014/33/AB kapsamında geçerli Modül H belgesi (sitede 95/16/EC)</li>
  <li>Hasta asansörlerinin EN 81-20/50 uygunluğu</li>
  <li>Güncel TSE Hizmet Yeterlilik Belgesi (sitedeki 12.11.2020'de sona eriyor)</li>
  <li>Azerbaycan projeleri: ad, yıl, referans izni</li>
  <li>Montaj modeli: yerel ortak, süpervizyon, garanti, yedek parça</li>
  <li>İhracat kapasitesi ve teklif koşulları</li></ul></div>
</div>
<div class="next"><div><b>Sonraki adım:</b> 20 dakikalık bir değerlendirme görüşmesinde ülke ve ürün seçimini birlikte netleştirmek.</div><a href="{URL}">{short(URL)}</a></div>'''))

CSS = """
@page{size:338.67mm 190.5mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,sans-serif;color:#13212e;-webkit-print-color-adjust:exact;print-color-adjust:exact}
a{color:#8a5f17;text-decoration:none;border-bottom:1px solid rgba(138,95,23,.35)}
.pg{width:338.67mm;height:190.5mm;position:relative;overflow:hidden;page-break-after:always;padding:16mm 18mm 16mm 26mm;background:#fff}
.pg:last-child{page-break-after:auto}
.rail{position:absolute;left:0;top:0;bottom:0;width:9mm;background:#0f2233}
.rail::after{content:"";position:absolute;left:3.3mm;top:0;bottom:0;width:2.4mm;border-left:1px solid #b07d2b;border-right:1px solid #b07d2b;opacity:.6}
header{display:flex;gap:5mm;align-items:center;margin-bottom:7mm}
.fl{width:14mm;height:14mm;border-radius:2mm;background:#0f2233;color:#d6a552;display:grid;place-items:center;font:700 15pt 'JetBrains Mono',monospace}
.k{font:600 8.8pt 'JetBrains Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#b07d2b}
h2{margin:1mm 0 0;font-size:24pt;letter-spacing:-.01em;line-height:1.15}
h3{margin:0 0 3mm;font-size:13pt}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:7mm}
.g2.w{grid-template-columns:1.1fr 1fr}.g2.m{grid-template-columns:1fr 1.15fr}
.g3{display:grid;grid-template-columns:1fr 1fr 1.1fr;gap:6mm}
.g2>div,.g3>div{min-width:0}
.box{border:1px solid #dde3e9;border-radius:3mm;padding:4.5mm 5mm;background:#fff;margin-bottom:5mm}
.chkbox{background:#fdf6f4;border-color:#efd5d0}
ul,ol{margin:0;padding-left:5mm;font-size:11pt;line-height:1.5;color:#2e3d4b}
li{margin:1.4mm 0}
.t{width:100%;border-collapse:collapse;font-size:10.4pt}
.t td,.t th{padding:2.3mm 2.6mm;border-bottom:1px solid #e6ebf0;text-align:left;vertical-align:top}
.t th{font-size:7.6pt;text-transform:uppercase;letter-spacing:.06em;color:#6b7886;background:#f5f7f9}
.data td{font-size:10.8pt}.n{font-variant-numeric:tabular-nums}
tr.hl td{background:#f6eedd;font-weight:600}
.tag{display:inline-block;font-size:8.2pt;font-weight:600;padding:.5mm 2mm;border-radius:3mm;margin-right:1mm;white-space:nowrap}
.ok{background:#e3f2ea;color:#1f7a4d}.inf{background:#e6eef6;color:#3b4a58}.chk{background:#f8e4e1;color:#a33a2f}
.fit{background:#e3f2ea;color:#1f7a4d}
.src{font-size:9pt;color:#6b7886;margin:2.5mm 0 0;line-height:1.45}
.cos{display:grid;grid-template-columns:repeat(5,1fr);gap:4mm}
.co{border:1px solid #dde3e9;border-top:3px solid #b07d2b;border-radius:2.5mm;padding:4mm;font-size:9.7pt;display:flex;flex-direction:column}
.coh{display:flex;flex-direction:column;gap:1.5mm;align-items:flex-start}
.coh b{font-size:12pt;line-height:1.2}
.meta{color:#6b7886;font-size:8.6pt;margin:2mm 0;line-height:1.4}
.co p{margin:0 0 2mm;line-height:1.45;color:#2e3d4b}
.co dl{margin:auto 0 0;font-size:9pt;line-height:1.4}.co dt{color:#6b7886;font-weight:600;margin-top:1.6mm}.co dd{margin:0}
.mail{border:1px solid #dde3e9;border-radius:3mm;overflow:hidden}
.mbar{background:#fbf0d9;color:#8a5a00;font-size:9.2pt;font-weight:700;padding:2.5mm 4mm}
.mh{font-size:10pt;padding:2.5mm 4mm;border-bottom:1px solid #e6ebf0}
.mb{white-space:pre-wrap;font-size:10pt;line-height:1.5;padding:3.5mm 4mm;color:#1d2b38}
.next{display:flex;justify-content:space-between;align-items:center;background:#0f2233;color:#fff;border-radius:3mm;padding:5.5mm 7mm;font-size:12pt}
.next a{color:#d6a552;border-color:rgba(214,165,82,.5);font-weight:600}
.foot{position:absolute;left:26mm;right:18mm;bottom:7mm;display:flex;justify-content:space-between;font-size:8.4pt;color:#8a96a2;border-top:1px solid #e6ebf0;padding-top:2mm}
.foot a{color:#8a5f17}
.cover{background:#0f2233;color:#fff;padding:0}
.cover .shaft{position:absolute;right:22%;top:0;bottom:0;width:52mm;border-left:1px solid rgba(214,165,82,.45);border-right:1px solid rgba(214,165,82,.45);background:linear-gradient(180deg,rgba(214,165,82,.02),rgba(214,165,82,.10))}
.cover::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 1px,transparent 1px 32mm)}
.cv{position:absolute;left:24mm;top:30mm;width:205mm}
.cover h1{font-size:40pt;margin:5mm 0 3mm;letter-spacing:-.02em;line-height:1.05}
.cover h1 span{color:#d6a552}
.sub{font-size:17pt;color:#c9d4de;margin:0 0 12mm}
.pill-row{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:4mm}
.pill-row div{border:1px solid rgba(255,255,255,.18);border-radius:2.5mm;padding:3.5mm 4mm;background:rgba(255,255,255,.04)}
.pill-row small{display:block;font-size:7.5pt;text-transform:uppercase;letter-spacing:.08em;color:#9fb0bf;margin-bottom:1mm}
.pill-row b{font-size:11pt}
.prep{margin-top:12mm;color:#c9d4de;font-size:10.5pt}
.qrbox{position:absolute;right:18mm;bottom:20mm;display:flex;gap:4mm;align-items:center;background:#fff;color:#13212e;border-radius:3mm;padding:4mm}
.qrbox img{width:24mm;height:24mm}
.qrbox small{display:block;font-size:7.6pt;color:#6b7886;margin-bottom:1mm;width:42mm}
.qrbox a{font-size:8.6pt;font-weight:600}
.foot.light{color:#9fb0bf;border-color:rgba(255,255,255,.15);left:24mm}
"""

doc = f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Ersan Asansör × Callypso — Örnek Çalışma</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
out_html = ROOT / "build/pdf.html"
out_html.write_text(doc, encoding="utf-8")
pdf = ROOT / "output/Ersan_Asansor_Callypso_Ornek_Calisma.pdf"
pdf.parent.mkdir(exist_ok=True)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{out_html}',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{pdf}',width:'338.67mm',height:'190.5mm',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
print(pdf, pdf.stat().st_size)
