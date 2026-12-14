# -*- coding: utf-8 -*-
"""site/index.html ve site/adaylar.csv üretir:  python3 build.py"""
import csv, html, os, re
from data import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
os.makedirs(OUT, exist_ok=True)
esc = html.escape
order = []


def cite(keys):
    out = []
    for k in keys:
        if k not in order:
            order.append(k)
        i = order.index(k) + 1
        out.append(f'<a class="cite" href="#k{i}" title="{esc(SRC[k][1])}">[{i}]</a>')
    return "".join(out)


def tag(kind):
    m = {"D": ("Doğrulanmış", "t-ok"), "B": ("Şirket beyanı", "t-cl"), "H": ("Analiz / hipotez", "t-hy"), "T": ("Yalaz teyidi gerekli", "t-q")}
    t, c = m[kind]
    return f'<span class="tag {c}">{t}</span>'


def score(s):
    return f'<span class="score s{s}">{s}/5</span>'


S = []
add = S.append

# ---------------------------------------------------------------- hero
add(f"""
<header class="hero"><div class="wrap">
<p class="eyebrow">Ön analiz · Yalaz Boya × CallypsoTech · Kontrol tarihi {CHECK}</p>
<h1>Yalaz Boya için ihracat müşteri bulma: ürün–alıcı eşleşmesi, pazar ve aday analizi</h1>
<p class="lead">Bu doküman Yalaz Boya'nın resmî web sitesi, ürün sayfaları, teknik dokümanları ve kamuya açık kaynaklarla hazırlanmış bir <b>ön çalışmadır</b>.
Mevcut ihracat pazarları, distribütörler, kapasite ve ticari koşullar henüz Yalaz Boya'dan alınmadığı için pazar ve aday önerileri <b>doğrulanacak hipotez</b> olarak sunulmuştur.
Konşimento, gümrük veya sevkiyat verisi kullanılmamıştır.</p>
<p><a class="pdfbtn" href="Yalaz_Boya_CallypsoTech_Ihracat_Analizi.pdf" download>⬇ 6 sayfalık PDF özetini indir</a></p>
<div class="legend">{tag('D')} {tag('B')} {tag('H')} {tag('T')}</div>
</div></header>
<nav class="toc wrap">
<a href="#s1">1 Özet</a><a href="#s2">2 Profil</a><a href="#s3">3 Ayrım</a><a href="#s4">4 Ürün→Alıcı</a><a href="#s5">5 Pazarlar</a><a href="#s6">6 Yöntem</a>
<a href="#s7">7 Adaylar</a><a href="#s8">8 Sinyaller</a><a href="#s9">9 Lead sonrası</a><a href="#s10">10 CallypsoTech akışı</a><a href="#s11">11 Sorular</a><a href="#s12">12 Pilot</a><a href="#s13">13 Kaynakça</a>
</nav><main class="wrap">
""")

# ---------------------------------------------------------------- 1
add(f"""
<section id="s1"><h2><span>1</span> Yönetici özeti</h2>
<div class="grid2">
<div class="card accent"><h4>1 · Geniş portföy, rol ürün grubuna göre değişiyor</h4>
<p>Sitede 11 ürün grubu ve 124 ürün sayfası var (109 boya/kimyasal, 15 aksesuar). İnşaat boyalarında üreticilik TSE belgesiyle destekleniyor; diğer gruplarda yalnızca genel beyan ve iş ilanı var. Aksesuarlar muhtemelen ticari ürün.{cite(['urungr','tse_pdf','li_job'])}</p></div>
<div class="card accent"><h4>2 · AEB'ye yönelik kayıt geçmişi görünüyor</h4>
<p>Sertifikalar sayfasında 19 SGR belgesi listeleniyor: Rusya 2023, Belarus 2021, Kırgızistan 2020, Dağıstan 2025. Site 5 dilli ve ayrı bir export@ adresi var. Güncel ihracat ülkeleri ve distribütörler kaynaklarda yok; ilk görüşmede sorulmalı.{cite(['sert','home','iletisim'])}</p></div>
<div class="card accent"><h4>3 · İhracat için teknik dosya hazırlığı darboğaz olabilir</h4>
<p>102 üründe TDS var ama Türkçe ve 2020 tarihli. SDS yalnızca 1 üründe var ve eski formatta. "TSE Belgesi" bağlantısı 102 üründe aynı dosyayı açıyor: kapsamı iç cephe su bazlı boya, belgede son geçerlilik 10.01.2022. Bir ürünün EN sayfası TR teknik bilgisiyle çelişiyor.{cite(['p_plus','msds_plus','tse_pdf','p_mma_en'])}</p></div>
<div class="card accent"><h4>4 · Kafkasya'da Türk menşei yerleşik, Sırbistan'da değil</h4>
<p>2025'te Türkiye, solvent bazlı boya ithalatının (HS 3208) Gürcistan'da %43'ünü, Azerbaycan'da %64'ünü karşılıyor; iki ülkede de 1. tedarikçi. Sırbistan'da payı %3; İtalya ve Almanya baskın.{cite(['ct_ge','ct_az','ct_rs'])}</p></div>
<div class="card accent"><h4>5 · Kanal seçimi ürün ailesine göre ayrılmalı</h4>
<p>Endüstriyel, marin ve refinish tarafında global markaların yerleşik distribütörleri var (Gürcistan'da Hempel, AkzoNobel ve PPG; Sırbistan'da PROHEMA). Bu yüzden ilk hedef olarak epoksi zemin ve korozyon koruma uygulayıcıları ile çok markalı refinish toptancıları daha gerçekçi görünüyor {tag('H')}.{cite(['gts','akzogeo','ppgc','prohema'])}</p></div>
<div class="card" style="border-top:4px solid #e0a100"><h4>Önerilen sonraki adım</h4>
<p>İlk görüşmede 8 zorunlu soruyu (bölüm 11) netleştirin. Ardından 8 haftalık, sınırlı bir pilot önerilir: <b>Gürcistan + Azerbaycan × epoksi zemin ve korozyon koruma uygulayıcıları + oto refinish toptancıları</b>. Bu öneri, Yalaz'ın onayına bağlı bir hipotezdir. Sırbistan'da yalnızca yol işaretleme ve epoksi zemin nişi masa başında test edilir.</p></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 2
rows = "".join(
    f"<tr><td><b>{g}</b><br><span class='muted'>{n} ürün</span></td><td>{ex}</td><td>{base}</td><td>{buyer}</td><td>{role} {cite(src)}</td></tr>"
    for g, n, ex, base, buyer, role, src in PORTFOLIO)
add(f"""
<section id="s2"><h2><span>2</span> Kaynaklı ve tarihli Yalaz Boya / ürün / marka profili</h2>
<div class="grid3">
<div class="card"><h4>Şirket</h4><ul>
<li>Yalaz Boya A.Ş. · Torbalı/İzmir merkez ve üretim; Ankara ve Şanlıurfa lokasyonları.{cite(['iletisim'])}</li>
<li>1993'ten beri faaliyette; ISO 9001 ve 14001 belgeli olduğunu belirtiyor {tag('B')}.{cite(['hakk','kalite'])}</li>
<li>TSE marka tescil, İmalat Yeterlilik ve 1. Sınıf GSM belgelerine sahip olduğunu belirtiyor {tag('B')}.{cite(['uretim'])}</li>
<li>Marka sloganı "Rengini baştan yaz". Yönetim kurulu Yalaz ailesinden oluşuyor.{cite(['yonetim'])}</li></ul></div>
<div class="card"><h4>İhracat izleri</h4><ul>
<li>19 SGR belgesi (AEB): Rusya 2023 (sentetik polimer esaslı astar/emaye/vernik, su bazlı emaye/vernik, PU sertleştirici), Belarus 2021 (epoksi/PU astar, endüstriyel astar), Kırgızistan 2020 (selülozik, PU), Dağıstan 2025 (iç cephe su/solvent bazlı).{cite(['sert'])}</li>
<li>Site TR/EN/AR/FR/RU; ayrı bir export@ adresi var.{cite(['home','iletisim'])}</li>
<li>Yurt dışı bayi veya distribütör listesi yok.{cite(['magaza'])}</li></ul></div>
<div class="card"><h4>Teknik hizmet ve dijital varlıklar</h4><ul>
<li>Teknik servis: sistem seçimi, boya hattı incelemesi, hat denemesi, fırın sıcaklık ölçümü {tag('B')}.{cite(['teknik'])}</li>
<li>LinkedIn şirket sayfası resmî siteden bağlantılı ve doğrulandı. İş ilanları Torbalı'da boya imalatı yapıldığını gösteriyor.{cite(['li_yalaz','li_job'])}</li>
<li>AR-GE sayfası "henüz yayınlanmadı" uyarısı veriyor.{cite(['arge'])}</li></ul></div>
</div>
<h3 style="margin-top:18px">Ürün grubu → kullanım → olası alıcı ve Yalaz'ın rolü</h3>
<p class="small">Teknik baz ve kullanım alanları ürün sayfalarındaki tanımlardan alındı. Bir ürünün sitede listelenmesi, onun Yalaz tarafından üretildiğini tek başına kanıtlamaz.</p>
<div class="tw"><table><thead><tr><th>Ürün grubu</th><th>Örnek ürünler</th><th>Teknik baz (sitede)</th><th>Olası alıcı tipi</th><th>Yalaz rolü ve güven düzeyi</th></tr></thead><tbody>{rows}</tbody></table></div>
<h3 style="margin-top:18px">HS kodu notu</h3>
<p class="small">Aşağıdaki eşleştirme pazar verisini okumak için kullanılan <b>yaklaşık</b> bir sınıflamadır, ürün bazında HS kodu ataması değildir. Kesin kod formülasyona, ortama (su/solvent) ve kullanım alanına göre gümrük müşaviriyle belirlenmelidir.</p>
<div class="tw"><table><thead><tr><th>HS</th><th>Tanım (özet)</th><th>Yalaz'da olası karşılık (teyit gerekir)</th></tr></thead><tbody>
<tr><td>3208</td><td>{HSDESC['3208']}</td><td>Endüstriyel alkid, epoksi, PU, 2K akrilik oto, selülozik, sentetik, solventli yol çizgi</td></tr>
<tr><td>3209</td><td>{HSDESC['3209']}</td><td>İç/dış cephe emülsiyonlar, su bazlı vernik/yol çizgi/tenis kort</td></tr>
<tr><td>3214</td><td>{HSDESC['3214']}</td><td>Macun/dolgu niteliğindeki ürünler (varsa)</td></tr>
<tr><td>3814</td><td>{HSDESC['3814']}</td><td>Tiner grubu</td></tr>
<tr><td>—</td><td>Toz boya, aerosol sprey, aksesuar</td><td>Sınıflandırma ve taşıma koşulları ayrıca belirlenmeli (aerosoller ayrı tehlikeli madde sınıfında taşınır)</td></tr>
</tbody></table></div>
</section>
""")

# ---------------------------------------------------------------- 3
vlist = "".join(f"<li>{tag(k)} {t}{cite(s)}</li>" for t, s, k in VERIFIED)
ilist = "".join(f"<li>{tag('H')} {t}</li>" for t in INFER)
clist = "".join(f"<li>{tag('T')} {t}</li>" for t in CONFIRM)
add(f"""
<section id="s3"><h2><span>3</span> Doğrulanmış bilgiler, analiz/çıkarımlar ve Yalaz Boya'dan teyit edilecekler</h2>
<div class="grid3">
<div class="card"><h4>Doğrulanmış / kaynakta görülen</h4><ul class="obs">{vlist}</ul></div>
<div class="card"><h4>Analiz ve çıkarım</h4><ul class="obs">{ilist}</ul>
<h4 style="margin-top:14px">Test edilecek iş hipotezleri (soru)</h4><ul class="obs">
<li>İnşaat boyaları ile epoksi/endüstriyel ürünler için farklı pazar ve satış akışları mı gerekiyor?</li>
<li>Distribütörlük satışı, uygulayıcıya doğrudan satış ve teknik deneme süreci ayrı ayrı mı takip edilmeli?</li>
<li>TDS/SDS, numune ve teklif talepleri tek bir süreçte görünür hâle getirilebilir mi?</li>
<li>Gürcistan/Azerbaycan'da Türk menşei bir avantaj mı, yoksa Türk markaları arasında fiyat rekabetine mi dönüşüyor?</li></ul></div>
<div class="card"><h4>Yalaz Boya'dan teyit edilecekler</h4><ul class="obs">{clist}</ul></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 4
mrows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in MATCH)
add(f"""
<section id="s4"><h2><span>4</span> Ürün grubu → alıcı tipi → karar verici eşleştirmesi</h2>
<p class="small">Ürün aileleri tek bir alıcı listesinde birleştirilmedi. "Öncelik" sütunu bu ön analizin önerisidir {tag('H')}; Yalaz'ın öncelikli ürünleri öğrenildiğinde değişir.</p>
<div class="tw"><table><thead><tr><th>Ürün grubu</th><th>Alıcı tipi</th><th>Karar verici rolleri</th><th>Olası satın alma süreci</th><th>Öncelik</th></tr></thead><tbody>{mrows}</tbody></table></div>
<p class="note small" style="margin-top:12px"><b>Elenen veya ertelenen segmentler:</b> Ticari gemi kaplamaları (sınıf onayı ve geniş sistem gerekir; ürün yelpazesi dar). Private label (Yalaz'ın modeli teyit edilmedi). Global markaların münhasır distribütörleri (bölüm 7'de "kontrol" etiketli).</p>
</section>
""")

# ---------------------------------------------------------------- 5
def trade_table(country):
    r = ""
    for hs, w24, t24, p24, k24, w25, t25, p25, k25, top in TRADE[country]:
        f = lambda x, d: f"{x:.{d}f}".replace(".", ",")
        r += f"<tr><td>{hs}</td><td>{f(w24,1)}</td><td>{f(t24,2)} (%{p24} · {k24}.)</td><td>{f(w25,1)}</td><td>{f(t25,2)} (%{p25} · {k25}.)</td><td>{top}</td></tr>"
    return f"<div class='tw'><table><thead><tr><th>HS</th><th>2024 toplam ithalat</th><th>2024 Türkiye (pay · sıra)</th><th>2025 toplam</th><th>2025 Türkiye</th><th>2025 ilk 3 tedarikçi</th></tr></thead><tbody>{r}</tbody></table></div><p class='small'>Milyon USD, ithalatçı ülke beyanı (UN Comtrade, CIF esaslı ithalat değeri).</p>"

mk = ""
ckey = {"Gürcistan": "ct_ge", "Azerbaycan": "ct_az", "Sırbistan": "ct_rs"}
for m in MARKETS:
    why = "".join(f"<li>{t}{cite(s)}</li>" for t, s in m["why"])
    mk += f"""<div class="market"><div class="mh"><div class="rank">{m['rank']}</div><div><h3>{m['name']}</h3><p>Ürün odağı: {m['fit']} · Güven: {m['conf']}</p></div></div>
<ul>{why}</ul>
{trade_table(m['name'])}
<p><b>Mevzuat / lojistik:</b> {m['req']} {cite(m.get('srcx', []))} {tag('T')}</p>
<p><b>Risk:</b> {m['risk']}</p></div>"""
add(f"""
<section id="s5"><h2><span>5</span> Pazar önceliklendirmesi (en fazla üç pazar)</h2>
<p>Yalaz'ın mevcut ihracat pazarları ve münhasırlıkları bilinmediği için öneriler <b>hipotezdir</b> {tag('H')}. Başlangıç pazarları olarak Sırbistan ve Gürcistan incelendi, Azerbaycan veriye dayanarak eklendi. Ülke sıralaması genel inşaat büyüklüğüne değil, boya alt kalemlerindeki ithalata ve Türkiye'nin bu ithalattaki payına dayanıyor.</p>
{mk}
<p class="note small"><b>Değerlendirilmesi önerilen alternatif:</b> Kazakistan'ın 3208 ithalatı 2025'te 129,8 milyon USD (Rusya %43, Türkiye %5).{cite(['ct_kz'])} Yalaz'ın AEB SGR belgeleri bu pazarda giriş engelini düşürebilir. Ancak mevcut AEB ilişkileri bilinmeden dördüncü bir pazar analiz edilmedi. Rusya ile ilgili ticarette yaptırım ve ödeme kısıtları ayrıca hukuki değerlendirme gerektirir.</p>
</section>
""")

# ---------------------------------------------------------------- 6
add(f"""
<section id="s6"><h2><span>6</span> Araştırma yöntemi ve veri kaynaklarının sınırları</h2>
<div class="grid2">
<div class="card"><h4>Bu ön çalışmada ne yapıldı</h4><ul>
<li><b>Yalaz Boya kaynakları:</b> Resmî sitenin 11 ürün grubu ve 124 ürün sayfası tarandı. Örnek TDS, MSDS ve TSE PDF'leri açılıp okundu. Kurumsal sayfalar ve LinkedIn şirket sayfası incelendi.</li>
<li><b>Şirket keşfi:</b> Ülke ve segment bazlı web aramaları yapıldı (Apify Google Search Scraper ile, 3 ülkede 32 sorgu). Bulunan şirketlerin resmî siteleri tek tek açılarak ürün uyumu ve marka çakışması kontrol edildi.</li>
<li><b>Pazar verisi:</b> UN Comtrade'den HS 3208/3209/3210/3214/3814 ithalat verisi alındı (2024–2025, ülke beyanı).</li>
<li><b>Demo:</b> CallypsoTech Export Agent demosu canlı olarak gezildi (bölüm 10).</li></ul></div>
<div class="card"><h4>Ne yapılmadı / sınırlar</h4><ul>
<li><b>Konşimento (Bill of Lading), gümrük veya sevkiyat kaydı kullanılmadı.</b> Bu analizde hiçbir şirketin ithalat geçmişi iddia edilmiyor. Yalaz böyle bir analiz isterse veri sağlayıcı, erişim ve hukuki kullanım ayrıca tanımlanmalı.</li>
<li><b>Apollo bu ön çalışmada sorgulanmadı.</b> Karar verici alanları rol bazlı yazıldı; yalnızca kamuya açık LinkedIn'de görünen yönetici unvanları not edildi. Pilotta Apollo, şirket ve profesyonel karar verici keşfi için kullanılacak bir üçüncü taraf B2B kaynağıdır. Apollo kaydı izin veya pazarlama rızası anlamına gelmez; verinin doğruluğu ayrıca kontrol edilmelidir.</li>
<li>Kişisel e-posta veya telefon tahmin edilmedi ya da üretilmedi. Hassas kişisel veri toplanmadı.</li>
<li>REFFIX sitesi bot koruması nedeniyle açılamadı; değerlendirme arama özetleri, LinkedIn ve BIA kaydına dayanıyor.</li>
<li>Her ülke ve kanal için veri kullanımı, doğrudan pazarlama ve elektronik iletişim mevzuatı ayrıca incelenmelidir. Herkese açık bir profil tek başına iletişim izni sağlamaz.</li></ul></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 7
cards = ""
for i, c in enumerate(CANDS, 1):
    web = f'<a href="{c["web"]}" target="_blank" rel="noopener">{esc(c["web"])}</a>' if c["web"] else "doğrulanmadı"
    lbl = "Öncelikli aday" if c["kind"] == "buyer" else "Kontrol / çakışma"
    cards += f"""<div class="cand {'buyer' if c['kind']=='buyer' else 'partner'}" data-kind="{c['kind']}" data-country="{c['c'].split(' /')[0]}">
<div class="ch"><span class="no">#{i}</span><div><h3>{c['n']}</h3><p>{c['c']} · {c['t']} · <span class="pill">{lbl}</span></p></div>{score(c['score'])}</div>
<dl><dt>Resmî site</dt><dd>{web}</dd>
<dt>Faaliyet (kaynakta)</dt><dd>{c['act']}</dd>
<dt>Yalaz ürün grubu</dt><dd>{c['grp']}</dd>
<dt>Uyum gerekçesi</dt><dd>{c['fit']} {tag('H')}</dd>
<dt>Karar verici</dt><dd>{c['dm']}</dd>
<dt>İletişim</dt><dd>{c['contact']}</dd>
<dt>Satın alma sinyali</dt><dd>{c['sig']}</dd>
<dt>Çakışma / not</dt><dd>{c['conflict']}</dd>
<dt>Kişiselleştirme</dt><dd>{c['angle']}</dd>
<dt>İlk adım</dt><dd>{c['first']}</dd>
<dt>Güven</dt><dd>{c['conf']} · kontrol {CHECK} {cite(c['src'])}</dd></dl></div>"""
nb = sum(1 for c in CANDS if c["kind"] == "buyer")
add(f"""
<section id="s7"><h2><span>7</span> Kaynak bağlantılı potansiyel müşteri örnek listesi</h2>
<p>{len(CANDS)} şirket incelendi: {nb} tanesi öncelikli aday, {len(CANDS)-nb} tanesi kanal çakışması veya düşük uyum nedeniyle "kontrol" etiketli. Hiçbiri Yalaz'ın müşterisi ya da kesin alıcısı değildir. Puan, kaynakta görülen ürün ve kanal uyumuna göre verildi (1–5).
<a href="adaylar.csv">⬇ CSV olarak indir</a></p>
<div class="filters"><button data-f="all" class="on">Tümü</button><button data-f="buyer">Öncelikli adaylar</button><button data-f="check">Kontrol / çakışma</button>
<button data-c="Gürcistan">Gürcistan</button><button data-c="Azerbaycan">Azerbaycan</button><button data-c="Sırbistan">Sırbistan</button></div>
<div class="cands">{cards}</div>
<p class="small" style="margin-top:12px"><b>Hedef dışı bırakılan yerleşik kanallar</b> (rakip marka distribütörü): GTS Group (HEMPEL, Gürcistan){cite(['gts'])}, AkzoNobelGeo{cite(['akzogeo'])}, PPG Caucasus{cite(['ppgc'])}, Caspian Paint Supply (Jotun, Azerbaycan){cite(['caspian'])}, Polisan-Azərbaycan ve FAB Boya (yerel üretim){cite(['polisan_az','fab'])}, Beover (İtalyan ahşap boyaları, Sırbistan){cite(['beover'])}.</p>
</section>
""")

# ---------------------------------------------------------------- 8
srows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{d}</td><td>{conf}</td><td>{note}{cite(s)}</td></tr>" for a, b, d, s, conf, note in SIGNALS)
ty = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in SIG_TYPES)
crit = "".join(f"<tr><td><b>{x}</b></td><td>{y}</td><td>{z}</td></tr>" for x, y, z in SIG_CRITERIA)
lvl = "".join(f"<tr><td><b>{x}</b></td><td>{y}</td><td>{z}</td></tr>" for x, y, z in CONF_LEVELS)
card = "".join(f"<tr><td><b>{x}</b></td><td>{y}</td></tr>" for x, y in SIG_CARD)
dlv = "".join(f"<li>{x}</li>" for x in SIG_DELIVERY)
add(f"""
<section id="s8"><h2><span>8</span> Sinyaller: nasıl değerlendiriyor ve Yalaz'a iletiyoruz</h2>
<p class="small"><b>Sinyal</b>, bir firmanın veya pazarın boya ihtiyacı olabileceğini gösteren tarihli ve kaynaklı bilgidir. Bir proje veya hareketin varlığını gösterir; satın alma niyetinin kanıtı sayılmaz. Adayların çoğunda tarihli bir sinyal bulunamadı ve kartlarda bu açıkça belirtildi.</p>
<h3>Hangi sinyalleri arıyoruz</h3>
<div class="tw"><table><thead><tr><th>Tür</th><th>Örnek bilgi</th><th>Ne anlama gelir</th><th>Bu çalışmadan örnek</th></tr></thead><tbody>{ty}</tbody></table></div>
<h3 style="margin-top:18px">Her sinyali 7 soruyla değerlendiriyoruz</h3>
<div class="tw"><table><thead><tr><th>Kriter</th><th>Sorulan soru</th><th>Nasıl derecelendirilir</th></tr></thead><tbody>{crit}</tbody></table></div>
<div class="grid2" style="margin-top:18px"><div><h3>Güven düzeyi</h3><div class="tw"><table><thead><tr><th>Düzey</th><th>Koşul</th><th>Örnek</th></tr></thead><tbody>{lvl}</tbody></table></div>
<h3 style="margin-top:14px">Yalaz'a nasıl iletiyoruz</h3><ul>{dlv}</ul></div>
<div><h3>Örnek sinyal kartı</h3><div class="tw"><table>{card}</table></div></div></div>
<h3 style="margin-top:18px">Bu çalışmada bulunan sinyaller</h3>
<div class="tw"><table><thead><tr><th>Kim / nerede</th><th>Sinyal</th><th>Tarih</th><th>Güven</th><th>Yorum ve kaynak</th></tr></thead><tbody>{srows}</tbody></table></div>
</section>
""")

# ---------------------------------------------------------------- 9
st = "".join(f"<tr><td>{x}</td><td><b>{y}</b></td><td>{z}</td><td>{w}</td><td>{v}</td></tr>" for x, y, z, w, v in LEAD_STEPS)
rs = "".join(f"<tr><td><b>{x}</b></td><td>{y}</td><td>{z}</td><td>{v}</td></tr>" for x, y, z, v in RESPONSES)
add(f"""
<section id="s9"><h2><span>9</span> Lead bulunduktan sonra: incelenen adımlar ve yanıt yönetimi</h2>
<div class="tw"><table><thead><tr><th>#</th><th>Adım</th><th>Ne inceleniyor</th><th>Çıktı</th><th>Sorumlu / onay</th></tr></thead><tbody>{st}</tbody></table></div>
<h3 style="margin-top:18px">Gelen yanıtlar nasıl ele alınıyor</h3>
<div class="tw"><table><thead><tr><th>Yanıt türü</th><th>Neye bakılıyor</th><th>Sonraki adım</th><th>Karar / onay</th></tr></thead><tbody>{rs}</tbody></table></div>
<p class="small"><b>Onay ilkesi:</b> Müşteriye giden her mesaj, teknik cevap, fiyat, MOQ, termin, belge ve sertifika bilgisi Yalaz onayından geçer. CallypsoTech tahmini bilgi üretmez; eksik bilgi "Yalaz'a sorulacak" olarak işaretlenir.</p>
</section>
""")

# ---------------------------------------------------------------- 10
drows = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in DEMO_STEPS)
add(f"""
<section id="s10"><h2><span>10</span> CallypsoTech Export Agent demo akışının Yalaz Boya'ya uyumu</h2>
<p>Demo {CHECK} tarihinde canlı olarak incelendi.{cite(['demo'])} Ekranda "DEMO MODU" etiketi var. Veriler kurgusal bir ofis mobilyası üreticisine ait (Atlas Office Furniture; Nordhaus, Van Dijk, Gulf Interiors gibi müşteriler; .example e-posta adresleri). Ajan ekranında "Gerçek yapay zekâ bağlı değildir; yanıtlar demo senaryosuna göre önceden tanımlıdır" yazıyor. Müşteri bulma ekranı "gerçek araştırma yapılmaz" uyarısı veriyor, onay ekranında "gerçek e-posta gönderilmez" notu var. <b>Bu kayıtların hiçbiri Yalaz Boya verisi değildir.</b></p>
<div class="tw"><table><thead><tr><th>#</th><th>Akış adımı</th><th>Demoda görülen</th><th>Yalaz için uyarlama / geliştirme ihtiyacı</th></tr></thead><tbody>{drows}</tbody></table></div>
<div class="grid2" style="margin-top:14px">
<div class="card"><h4>Gerçek operasyon için gerekenler</h4><ul>
<li>Ürün ana verisi: 109 ürün × ambalaj × renk/RAL × A+B takım; TDS/SDS bağlantıları ve dil sürümleri.</li>
<li>Fiyat listesi ve ticari kurallar (MOQ, Incoterms, termin). ERP ile senkronizasyon demonun kapsamı dışında.</li>
<li>E-posta ve CRM entegrasyonu (export@ kutusu), Apollo bağlantısı, kaynak ve kontrol tarihi alanları.</li>
<li>Talep sınıflandırma kuralları: katalog, TDS/SDS, numune, teknik soru, proje/ihale, fiyat.</li></ul></div>
<div class="card"><h4>İnsan onayında kalması gerekenler</h4><ul>
<li>Alıcıya giden her mesaj.</li>
<li>Fiyat, indirim, stok, teslim tarihi.</li>
<li>Teknik uygunluk ve ürün önerisi (teknik servis onayıyla).</li>
<li>Sertifika ve uygunluk beyanları, numune gönderimi, ADR/lojistik taahhütleri.</li></ul></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 11
ql = "".join(f"<li><b>{q}</b><br><span class='small'>Neden: {w}</span></li>" for q, w in QUESTIONS)
el = "".join(f"<li>{q}</li>" for q in EXTRA_Q)
add(f"""
<section id="s11"><h2><span>11</span> İlk görüşmede sorulacak sorular</h2>
<p class="small">Sitede cevabı bulunan konular (kuruluş yılı, ISO belgeleri, ürün grupları, teknik servis kapsamı, lokasyonlar) tekrar sorulmuyor.</p>
<h4>Zorunlu (8)</h4><ol class="qs">{ql}</ol>
<h4>Zaman kalırsa</h4><ul>{el}</ul>
<p class="note small"><b>Konşimento sorulursa:</b> Bu analizde konşimento veya sevkiyat verisi kullanılmadı. Şirket ve karar verici keşfi Apollo ile, olası satın alma sinyalleri ise kamuya açık kurumsal kaynaklarla araştırılır. Yalaz özellikle sevkiyat geçmişi analizi isterse veri ihtiyacı, erişim ve kullanım koşulları ayrıca tanımlanmalıdır.</p>
</section>
""")

# ---------------------------------------------------------------- 12
pm = "".join(f"<li>{m}</li>" for m in PILOT_METRICS)
add(f"""
<section id="s12"><h2><span>12</span> Ölçülebilir, sınırlı kapsamlı pilot önerisi</h2>
<div class="grid2">
<div class="card accent"><h4>Önerilen kapsam {tag('H')}</h4><ul>
<li><b>Süre:</b> 8 hafta.</li>
<li><b>Pazarlar:</b> Gürcistan ve Azerbaycan. Sırbistan'da yalnızca yol işaretleme ve epoksi zemin nişinde masa başı doğrulama.</li>
<li><b>Ürün aileleri:</b> (A) Epoksi zemin + epoksi/endüstriyel antikorozif sistem; (B) oto boya + tiner. Kesin seçim Yalaz'ın önceliğine göre yapılır.</li>
<li><b>Alıcı tipleri:</b> Zemin ve korozyon koruma uygulayıcıları, çok markalı refinish toptancıları.</li>
<li><b>Ön koşullar:</b> Seçilen ürünler için İngilizce TDS, güncel SDS, numune politikası ve onaylı fiyat aralığı.</li></ul></div>
<div class="card"><h4>Akış</h4><ol>
<li>Hafta 1–2: Yalaz verisiyle aday listesini genişletme ve puanlama, Apollo ile karar verici doğrulaması.</li>
<li>Hafta 2–3: Yalaz onaylı ilk temas şablonları ve gönderim.</li>
<li>Hafta 3–8: Talep sınıflandırma, numune/deneme takibi, onaylı verilerle teklif taslakları.</li>
<li>Hafta 8: Sonuç raporu ve devam kararı.</li></ol></div>
</div>
<h4>İzlenecek göstergeler</h4><ul>{pm}</ul>
<p class="small">Başlangıç verisi olmadığı için oran, gelir veya dönüşüm hedefi verilmedi. Pilot hedefleri Yalaz'ın başlangıç verileri ve ekip kapasitesi öğrenildikten sonra birlikte belirlenmelidir. Bu çalışma satış, toplantı, gelir veya pazar payı garantisi vermez.</p>
</section>
""")

# ---------------------------------------------------------------- 13
li = "".join(f'<li id="k{i}"><a href="{SRC[k][0]}" target="_blank" rel="noopener">{esc(SRC[k][1])}</a> <span class="muted">· yayın/veri: {SRC[k][2]} · kontrol: {CHECK}</span></li>' for i, k in enumerate(order, 1))
add(f"""
<section id="s13"><h2><span>13</span> Kaynakça ve kontrol tarihleri</h2>
<p class="small">Tüm bağlantılar {CHECK} tarihinde kontrol edildi. "—" yayın tarihi olmayan kurumsal sayfaları gösterir. Sitelerdeki sayısal ve performans ifadeleri şirket beyanıdır, bağımsız olarak doğrulanmamıştır.</p>
<ol class="refs">{li}</ol>
</section>
</main>
<footer class="wrap"><p>Hazırlayan: CallypsoTech · Yalaz Boya için ön analiz · {CHECK}. Bu doküman paylaşım amaçlı bir ön çalışmadır ve satış, gelir veya ihracat sonucu garantisi vermez.</p></footer>
""")

CSS = """
:root{--ink:#1b1f2a;--mut:#5f6675;--bg:#f6f5f2;--card:#fff;--line:#e2dfd8;--acc:#b4321f;--acc2:#fbe9e5;--warn:#9a5b00}
*{box-sizing:border-box}body{margin:0;font:15.5px/1.6 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
.wrap{max-width:1180px;margin:0 auto;padding:0 22px}
.hero{background:linear-gradient(135deg,#2a1414,#b4321f 70%,#d9822b);color:#fff;padding:56px 0 40px}
.pdfbtn{display:inline-block;background:#fff;color:#b4321f;font-weight:700;padding:8px 14px;border-radius:8px;text-decoration:none;margin:6px 0 4px}.hero h1{font-size:33px;line-height:1.2;margin:8px 0 14px;max-width:900px}.lead{max-width:880px;opacity:.94}
.eyebrow{text-transform:uppercase;letter-spacing:.08em;font-size:12px;opacity:.85;margin:0}
.legend{margin-top:16px}.legend .tag{margin-right:6px}
.toc{display:flex;flex-wrap:wrap;gap:6px;padding:14px 22px;position:sticky;top:0;background:rgba(246,245,242,.96);backdrop-filter:blur(6px);z-index:5;border-bottom:1px solid var(--line)}
.toc a{font-size:12.5px;color:var(--ink);text-decoration:none;padding:4px 9px;border:1px solid var(--line);border-radius:20px;background:#fff}.toc a:hover{border-color:var(--acc)}
section{padding:34px 0 10px;border-bottom:1px solid var(--line)}
h2{font-size:24px;margin:0 0 14px;display:flex;align-items:center;gap:10px}h2 span{background:var(--acc);color:#fff;border-radius:8px;font-size:14px;min-width:30px;height:30px;display:inline-flex;align-items:center;justify-content:center}
h3{font-size:17px;margin:0}h4{margin:0 0 8px;font-size:15px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:14px;margin:14px 0}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin:14px 0}
.card,.market,.mail,.cand{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.card.accent{border-top:4px solid var(--acc)}.card ul,.market ul{padding-left:18px;margin:6px 0}.card p{margin:6px 0}
.note{background:#fff8e8;border-left:4px solid #e0a100;padding:10px 14px;border-radius:6px}
.small{font-size:13px;color:var(--mut)}.muted{color:var(--mut);font-size:12.5px}
.tag{display:inline-block;font-size:11px;font-weight:600;padding:2px 8px;border-radius:10px;white-space:nowrap;vertical-align:middle}
.t-ok{background:#dff3e6;color:#17663a}.t-cl{background:#e6eefb;color:#234d91}.t-hy{background:#f3e9fb;color:#6b2f91}.t-q{background:#fdebd9;color:#924b0a}
.tw{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:12px;margin:8px 0}
table{border-collapse:collapse;width:100%;font-size:13.5px}th,td{text-align:left;vertical-align:top;padding:9px 11px;border-bottom:1px solid var(--line)}th{background:#f1eee8;font-size:12.5px}
.cite{font-size:11px;text-decoration:none;color:var(--acc);margin-left:2px;vertical-align:super}
.obs li{margin-bottom:8px}
.market{margin:14px 0}.mh{display:flex;gap:12px;align-items:center;margin-bottom:6px}.mh p{margin:2px 0 0;color:var(--mut);font-size:13.5px}
.rank{background:var(--acc);color:#fff;font-weight:700;border-radius:50%;width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-size:17px;flex:none}
.filters{display:flex;gap:8px;margin:10px 0 14px;flex-wrap:wrap}.filters button{border:1px solid var(--line);background:#fff;border-radius:20px;padding:6px 14px;cursor:pointer;font:inherit;font-size:13px}.filters button.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.cands{display:grid;grid-template-columns:repeat(auto-fit,minmax(480px,1fr));gap:14px}
.cand.partner{border-left:4px solid #9a8f80}.cand.buyer{border-left:4px solid var(--acc)}
.ch{display:flex;gap:12px;align-items:flex-start}.ch>div{flex:1}.ch p{margin:3px 0 0;font-size:13px;color:var(--mut)}
.no{font-weight:700;color:var(--mut);font-size:13px;padding-top:2px}
.pill{background:var(--acc2);color:var(--acc);padding:1px 8px;border-radius:10px;font-size:12px}
.score{font-weight:700;border-radius:8px;padding:4px 9px;font-size:13px;flex:none}.s5,.s4{background:#dff3e6;color:#17663a}.s3{background:#fff2cc;color:#7a5a00}.s2,.s1{background:#f6e0e0;color:#8a2a2a}
dl{display:grid;grid-template-columns:150px 1fr;gap:5px 12px;margin:12px 0 0;font-size:13.5px}dt{color:var(--mut);font-weight:600}dd{margin:0}
.mail{font-size:14px}.mail p{margin:7px 0}
.qs li{margin-bottom:12px}.refs{font-size:13.5px}.refs li{margin-bottom:5px}.refs a{color:var(--ink)}
footer{padding:26px 22px 50px;color:var(--mut);font-size:13px}
@media(max-width:620px){.cands{grid-template-columns:1fr}dl{grid-template-columns:1fr}.hero h1{font-size:25px}}
@media print{.toc,.filters{display:none}.cand,.card,.market{break-inside:avoid}}
"""
JS = """let fk='all',fc='';const ap=()=>document.querySelectorAll('.cand').forEach(c=>c.style.display=((fk==='all'||c.dataset.kind===fk)&&(!fc||c.dataset.country===fc))?'':'none');
document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{if(b.dataset.f){fk=b.dataset.f;fc='';}else{fc=(fc===b.dataset.c)?'':b.dataset.c;}
document.querySelectorAll('.filters button').forEach(x=>x.classList.toggle('on',(x.dataset.f&&x.dataset.f===fk&&!fc)||(x.dataset.c&&x.dataset.c===fc)));ap();});"""

page = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Yalaz Boya × CallypsoTech – İhracat Müşteri Bulma Ön Analizi</title>
<style>{CSS}</style></head><body>
{''.join(S)}
<script>{JS}</script></body></html>"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

strip = lambda s: re.sub(r"<[^>]+>", "", s)
with open(os.path.join(OUT, "adaylar.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["No", "Şirket", "Ülke/Şehir", "Tür", "Durum", "Resmî site", "Faaliyet", "Yalaz ürün grubu", "Uyum gerekçesi (hipotez)", "Karar verici", "Sinyal", "Çakışma/not", "Uygunluk (1-5)", "Güven", "Kaynaklar", "Kontrol tarihi"])
    for i, c in enumerate(CANDS, 1):
        w.writerow([i, c["n"], c["c"], c["t"], "Öncelikli aday" if c["kind"] == "buyer" else "Kontrol/çakışma", c["web"], strip(c["act"]), strip(c["grp"]), strip(c["fit"]), strip(c["dm"]), strip(c["sig"]), strip(c["conflict"]), c["score"], c["conf"], " | ".join(SRC[k][0] for k in c["src"]), CHECK])
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
print("ok", len(page), "kaynak:", len(order), "aday:", len(CANDS))
