# -*- coding: utf-8 -*-
"""site/index.html ve site/adaylar.csv üretir:  python3 build.py"""
import csv, html, os, re
from data import *

OUT = os.path.join(os.path.dirname(__file__), "site")
os.makedirs(OUT, exist_ok=True)
esc = html.escape
order = []  # kaynakça sırası


def cite(keys):
    parts = []
    for k in keys:
        if k not in order:
            order.append(k)
        i = order.index(k) + 1
        parts.append(f'<a class="cite" href="#k{i}" title="{esc(SRC[k][1])}">[{i}]</a>')
    return "".join(parts)


def tag(kind):
    m = {"D": ("Doğrulanmış", "t-ok"), "B": ("Şirket beyanı", "t-cl"), "H": ("Analiz / hipotez", "t-hy"), "T": ("PechoM teyidi gerekli", "t-q")}
    t, c = m[kind]
    return f'<span class="tag {c}">{t}</span>'


def score(s):
    return '<span class="score s%d">%d/5</span>' % (s, s)


S = []  # sections
add = S.append

# ---------------------------------------------------------------- hero
add(f"""
<header class="hero">
  <div class="wrap">
    <p class="eyebrow">Örnek çalışma · PechoM × Callypso · Kontrol tarihi {CHECK}</p>
    <h1>PechoM için uluslararası müşteri bulma: örnek pazar ve aday analizi</h1>
    <p class="lead">Bu doküman, PechoM'un resmî web sitesinde sunduğu hizmet ve çözümlere dayanarak hazırlanmış bir <b>örnek ön analizdir</b>.
    Hedef ülkeler, öncelikli hizmetler ve kapasite bilgisi henüz PechoM'dan alınmadığı için pazar ve aday önerileri <b>doğrulanacak hipotez</b> olarak sunulmuştur.</p>
    <p><a href="PechoM_Callypso_Ornek_Analiz.pdf" style="color:#fff;font-weight:600">⬇ 6 sayfalık PDF özetini indir</a></p>
    <div class="legend">{tag('D')} {tag('B')} {tag('H')} {tag('T')}</div>
  </div>
</header>
<nav class="toc wrap">
  <a href="#s1">1 Özet</a><a href="#s2">2 Profil</a><a href="#s3">3 Ayrım</a><a href="#s4">4 Segmentler</a><a href="#s5">5 Kapsam</a>
  <a href="#s6">6 Pazarlar</a><a href="#s7">7 Yöntem</a><a href="#s8">8 Adaylar</a><a href="#s9">9 Sinyaller</a><a href="#s10">10 İlk temas</a>
  <a href="#s11">11 Callypso</a><a href="#s12">12 Sorular</a><a href="#s13">13 Pilot</a><a href="#s14">14 Kaynakça</a>
</nav>
<main class="wrap">
""")

# ---------------------------------------------------------------- 1 özet
obs = "".join(f"<li><b>{esc(a)}</b> {b} {cite(k)}</li>" for a, b, k in OBS)
add(f"""
<section id="s1"><h2><span>1</span> Yönetici özeti</h2>
<p>PechoM, gürültü problemini ölçümden kuruluma kadar uçtan uca ele alan, Bursa merkezli bir endüstriyel akustik mühendislik ve çözüm şirketi olarak kendini tanımlıyor {cite(['kurumsal'])}. Resmî kaynaklardan çıkan beş gözlem:</p>
<ol class="obs">{obs}</ol>
<div class="grid3">
  <div class="card"><h4>Seçilen örnek kapsam</h4><p>① Enerji: trafo/reaktör mantolama, kabin ve bariyer (+ transformatör test odası)<br>② Üretim hatları: pres atölyesi gürültü haritalandırma ve kabin</p></div>
  <div class="card"><h4>Pazar hipotezleri</h4><p>1. Suudi Arabistan · 2. Katar · 3. İspanya<br><small>Sıralama kaynaklı sinyal yoğunluğuna göre; PechoM'un ticari önceliği değildir.</small></p></div>
  <div class="card"><h4>Örnek çıktı</h4><p>15 kaynaklı şirket (12 alıcı adayı, 3 kanal/partner/mevcut ilişki), tarihli sinyaller, 2 ilk temas taslağı, Callypso akış eşlemesi, 8 soru, ölçülebilir pilot önerisi.</p></div>
</div>
<p class="note">Bu çalışmada <b>konşimento / Bill of Lading, gümrük veya sevkiyat kaydı kullanılmamıştır</b>. Araştırma resmî web siteleri, sektör yayınları ve kamuya açık kurumsal kaynaklarla yapılmıştır; Apollo bu örnek turda sorgulanmadı (ayrıntı: <a href="#s7">Bölüm 7</a>).</p>
</section>
""")

# ---------------------------------------------------------------- 2 profil
rows = "".join(
    f"<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td>{esc(c)}</td><td>{d}</td><td>{esc(e)}</td><td>{cite(k)}</td></tr>"
    for a, b, c, d, e, k in PROFILE)
add(f"""
<section id="s2"><h2><span>2</span> PechoM'un doğrulanmış hizmet / çözüm profili</h2>
<p>Tablodaki tüm bilgiler PechoM'un resmî sayfalarından alınmıştır ({tag('B')}); sayfalar {CHECK} tarihinde kontrol edildi. Performans ve garanti ifadeleri şirket beyanıdır, bağımsız doğrulanmamıştır.</p>
<div class="tw"><table><thead><tr><th>Hizmet / çözüm</th><th>Hedeflenen problem</th><th>Uygulama alanı</th><th>Kaynakta görülen PechoM rolü</th><th>İlgili alıcı türü</th><th>Kaynak</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small">* Akustik Ölçüm sayfasında standart "ISO 10524-2" olarak yazılmış; empedans tüpü yöntemi için yaygın standart ISO 10534-2'dir. Doğru atfın PechoM'dan teyidi önerilir. Kurumsal sayfadaki "Sertifikalarımız" bölümünde yalnızca CE görseli görülüyor; sertifika kapsamı belirtilmemiş.</p>
<p><b>İş modeli okuması</b> {tag('H')}: PechoM tek başına danışmanlık ya da katalog ürün satışı yapmıyor; kaynaklardaki projelerde <i>ölçüm → akustik analiz/tasarım → mekanik tasarım → üretim → montaj/süpervizörlük → son ölçüm</i> zincirini birlikte sunuyor {cite(['n_hitachi_qa','n_fagor'])}. Üretim beyanı akustik panel, akustik cam, ses kontrol sistemleri ve kabinlerle sınırlıdır {cite(['mt'])}. Ölçüm/haritalandırma ayrı hizmet olarak da satılıyor (ör. TEİAŞ trafo merkezlerinde 5 yıllık periyodik ölçüm) {cite(['n_teias'])}.</p>
<p><b>Referanslar sayfası</b>: 25 şirket logosu listeleniyor (ör. Hitachi, General Electric, Hyundai Electric, SGB-SMIT, Omterra, Efacec, Schuler, FAGOR, Oyak Renault, Nestle) {cite(['ref'])}. Sayfada ilişkinin niteliğine dair metin yok; bu nedenle logolar bu analizde <b>ne müşteri kanıtı ne potansiyel alıcı göstergesi</b> olarak kullanıldı — sadece "teyit edilecek ilişki" notu düşüldü.</p>
</section>
""")

# ---------------------------------------------------------------- 3 ayrım
add(f"""
<section id="s3"><h2><span>3</span> Doğrulanmış bilgi, hipotez ve teyit bekleyen konular</h2>
<div class="grid2">
<div class="card"><h4>{tag('D')} Kaynakla doğrulananlar</h4><ul>
<li>Hizmet ve çözüm başlıkları, hizmet zinciri ve montaj/süpervizörlük kapsamı {cite(['sv','mt'])}</li>
<li>Haberlerde tarihli yurt dışı projeler: Doha/Katar trafo kabini (Nis 2025), İspanya Fagor pres kabini (Ağu 2026), İtalya pres kabini (May 2021), Danimarka ölçümleri (Haz 2019) {cite(['n_hitachi_qa','n_fagor','n_italya','n_energinet'])}</li>
<li>Kore temsilcilik anlaşması (Mar 2024) {cite(['n_kore'])}</li>
<li>Pazarlama Yöneticisi Ezgi Eylül Atay'ın Viyana Industry Navigator'da PechoM'u temsili (Eki 2026) {cite(['n_vienna'])}</li>
</ul></div>
<div class="card"><h4>{tag('B')} Şirket beyanı (bağımsız doğrulanmadı)</h4><ul>
<li>"Garantili akustik çözümler", ses düşüm garantisi {cite(['sv','aa'])}</li>
<li>Mantolama: 10–12 dB(A), %40 daha düşük maliyet; kabin: 20–40 dB(A)'e kadar {cite(['mant','kabin'])}</li>
<li>Doha projesinde 2×275 MVA trafoda 15 dB(A) azaltım {cite(['n_hitachi_qa'])}</li>
<li>GE Vernova ile ~10 yıllık ortaklık (Transformer Magazine haberinde aktarılan) {cite(['tm_pechom'])}</li>
</ul></div>
<div class="card"><h4>{tag('H')} Analiz / hipotez</h4><ul>
<li>Trafo OEM'lerinin kapasite artışı mantolama ve test odası talebi doğurabilir</li>
<li>Yerleşim alanına yakın yeni trafo merkezleri kabin/bariyer şartı taşıyabilir</li>
<li>Pres OEM'leri (Fagor, Schuler) kanal olarak yeni pres atölyelerine erişim sağlayabilir</li>
<li>Yurt dışında en ölçeklenebilir giriş: OEM/EPC üzerinden spesifikasyona girmek</li>
</ul></div>
<div class="card"><h4>{tag('T')} PechoM teyidi gerekli</h4><ul>
<li>Hangi ülkelerde ölçüm, montaj ve süpervizörlük sahada verilebiliyor; kapasite ve ekip</li>
<li>Referans logolarının ve Doha/Fagor/Schuler vakalarının dış pazarda kullanım izni</li>
<li>Omterra, Schuler, Hitachi Energy ile ilişkinin kapsamı ve hesap sahipliği</li>
<li>Mevcut ihracat hedefleri, hariç tutulan pazarlar, partner/temsilci yapısı</li>
<li>Ölçüm standardı atfı (ISO 10524-2 / 10534-2) ve sertifika kapsamı</li>
</ul></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 4 segment
rows = "".join(f"<tr><td>{esc(a)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td><td>{esc(d)}</td></tr>" for a, b, c, d in SEGMENTS)
add(f"""
<section id="s4"><h2><span>4</span> Hizmet / çözüm → müşteri segmenti → karar verici fonksiyonu</h2>
<p>Karar verici fonksiyonları firma yapısına göre değişir; aşağıdaki roller {tag('H')} niteliğindedir ve her firmada Apollo/LinkedIn ile tek tek doğrulanmalıdır.</p>
<div class="tw"><table><thead><tr><th>Çözüm</th><th>Segment</th><th>Olası karar verici / etkileyici fonksiyonlar</th><th>Satın alma rolü</th></tr></thead><tbody>{rows}</tbody></table></div>
</section>
""")

# ---------------------------------------------------------------- 5 kapsam gerekçe
add(f"""
<section id="s5"><h2><span>5</span> Seçilen iki çözüm alanı ve gerekçesi</h2>
<div class="grid2">
<div class="card accent"><h4>① Enerji: trafo/reaktör gürültü kontrolü</h4>
<p>Mantolama, kabin, gürültü bariyeri; tamamlayıcı olarak transformatör test odası.</p><ul>
<li>PechoM'un en çok yurt dışı kanıtı olan alan: Doha kabin projesi, Energinet ölçümleri, Danimarka trafo sessizleştirme {cite(['n_hitachi_qa','n_energinet'])}</li>
<li>Sektör yayınında güncel görünürlük (Transformer Magazine, Mayıs 2026) ve trafo konferanslarına düzenli katılım {cite(['tm_pechom','n_vienna'])}</li>
<li>Mantolamanın "trafonun üretildiği fabrikada kurulabilir" olması OEM'ler için net bir satın alma bağlamı yaratıyor {cite(['mant'])}</li>
</ul></div>
<div class="card accent"><h4>② Üretim hatları: pres atölyesi</h4>
<p>Gürültü haritalandırma + modüler/sabit pres kabini.</p><ul>
<li>Fagor Arrasate (2026), İtalya (2021), Schuler presleri (2021), Ford Otosan Gölcük (2024) gibi tekrarlanan pres projeleri {cite(['n_fagor','n_italya','n_schuler','n_ford'])}</li>
<li>Pres OEM'leri üzerinden kanal kurulabilir (hipotez)</li>
<li>Haritalandırmayla başlayan düşük eşikli giriş mümkün {cite(['gh'])}</li>
</ul></div>
</div>
<p class="small">Test ve kontrol odaları ayrı segment olarak seçilmedi; trafo OEM'leriyle aynı alıcıya gittiği için ① içinde tamamlayıcı teklif olarak ele alındı. Bu seçim yalnızca örnek kapsamdır; PechoM'un ticari önceliği veya yurt dışı teslimat kapasitesi olduğu anlamına gelmez.</p>
</section>
""")

# ---------------------------------------------------------------- 6 pazarlar
mk = ""
for m in MARKETS:
    why = "".join(f"<li>{esc(t)} {cite(k)}</li>" for t, k in m["why"])
    mk += f"""<div class="market"><div class="mh"><span class="rank">{m['rank']}</span><div><h3>{m['name']}</h3><p>{m['areas']} · güven: <b>{m['conf']}</b> · {tag('H')}</p></div></div>
<ul>{why}</ul>
<p><b>Ekosistem:</b> {esc(m['eco'])}</p><p><b>Yerel gereklilikler:</b> {m['req']}</p><p><b>Risk:</b> {esc(m['risk'])}</p></div>"""
add(f"""
<section id="s6"><h2><span>6</span> Hedef pazar hipotezleri (en fazla üç)</h2>
<p>PechoM'un mevcut ihracat ülkeleri, hedefleri ve saha kapasitesi bilinmediğinden aşağıdaki üç pazar <b>doğrulanacak pazar hipotezi</b>dir. Değerlendirme ülke genelindeki pazar büyüklüğüne değil, <b>şirket bazında tarihli sinyallere</b> ve PechoM'un kendi sitesindeki deneyim izlerine dayanır. HS kodu/gümrük verisi hizmet ve proje satışı için anlamlı olmadığından kullanılmadı. Seyahat, lojistik ve maliyet için kaynak olmadığından hesaplama yapılmadı.</p>
{mk}
<p class="small">Değerlendirilip bu turda dışarıda bırakılanlar: Almanya (trafo OEM ve pres üreticileri yoğun, ancak yerel akustik rekabet güçlü ve PechoM'un mevcut ilişkileri — GE, SGB-SMIT, Schuler — hesap yönetimi konusu), Kore (temsilci üzerinden zaten yürüyor).</p>
</section>
""")

# ---------------------------------------------------------------- 7 yöntem
add(f"""
<section id="s7"><h2><span>7</span> Araştırma yöntemi ve veri kaynaklarının sınırları</h2>
<div class="grid2">
<div class="card"><h4>Kullanılan kaynaklar</h4><ul>
<li>PechoM resmî sitesindeki 11 yetenek/çözüm sayfası, alt çözüm sayfaları, referanslar ve 2019–2026 haberleri ({CHECK})</li>
<li>Aday şirketlerin resmî siteleri ve resmî duyuruları (ör. KAHRAMAA, CEER)</li>
<li>Sektör yayınları (Transformer Magazine, SaudiGulf Projects, Europa Press vb.)</li>
<li>Web arama: Apify Google Search Scraper ile ~55 hedefli sorgu; sonuçlar kaynak sayfalarında kontrol edildi</li>
</ul></div>
<div class="card"><h4>Sınırlar</h4><ul>
<li><b>Apollo bu örnek turda sorgulanmadı</b>; bu nedenle kişi adı, e-posta veya telefon yazılmadı. Karar verici kolonunda yalnızca fonksiyonlar var.</li>
<li>Apollo kaydı ileride kullanılsa da ithalat/sevkiyat geçmişi, satın alma niyeti veya iletişim izni anlamına gelmez.</li>
<li><b>Konşimento / Bill of Lading, gümrük ve sevkiyat kayıtları kullanılmadı</b>; böyle bir veri ayrı kaynak ve erişim koşulu gerektirir ve proje bazlı akustik hizmet için sınırlı bilgi verir.</li>
<li>Bazı sayfalar (ör. Global Transmission) erişimi engelledi; o sinyaller "arama özetinden" olarak işaretlendi.</li>
<li>Kamuya açık profiller iletişim izni kanıtı değildir; ülke ve kanala göre (ör. GDPR/İspanya, Körfez ülkeleri) veri kullanım kuralları ayrıca kontrol edilmelidir.</li>
</ul></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 8 adaylar
cards = ""
for i, c in enumerate(CANDS, 1):
    web = f'<a href="{c["web"]}" target="_blank" rel="noopener">{esc(re.sub("https?://(www.)?", "", c["web"]).rstrip("/"))}</a>' if c["web"] else "<i>doğrulanmadı</i>"
    kind = "buyer" if c["t"].startswith("Alıcı") else "partner"
    cards += f"""<article class="cand {kind}" data-kind="{kind}">
<div class="ch"><span class="no">{i:02d}</span><div><h3>{esc(c['n'])}</h3><p>{esc(c['c'])} · {web} · <span class="pill">{esc(c['t'])}</span></p></div>{score(c['score'])}</div>
<dl>
<dt>Faaliyet {tag('D')}</dt><dd>{c['act']} {cite(c['src'][:1])}</dd>
<dt>PechoM eşleşmesi {tag('H')}</dt><dd>{c['fit']}</dd>
<dt>Güncel sinyal</dt><dd>{c['sig']} {cite(c['src'])}</dd>
<dt>Not</dt><dd>{c['note']}</dd>
<dt>Karar verici fonksiyonu</dt><dd>{esc(c['dm'])} <span class="muted">(Apollo'da kişi doğrulanmadı)</span></dd>
<dt>Kişiselleştirme açısı</dt><dd>{esc(c['angle'])}</dd>
<dt>Düşük eşikli ilk adım</dt><dd>{esc(c['first'])}</dd>
<dt>Güven</dt><dd>{esc(c['conf'])} · kontrol {CHECK}</dd>
</dl></article>"""
add(f"""
<section id="s8"><h2><span>8</span> Potansiyel müşteri ve partner örnekleri</h2>
<p>Listelenen şirketler PechoM müşterisi veya kesin potansiyel alıcısı değildir; <b>analizle desteklenen aday/partner</b> örnekleridir. Uygunluk puanı (1–5) çözüm uyumu + sinyal güncelliği + erişilebilirlik birleşimidir. Tablo olarak indirmek için: <a href="adaylar.csv">adaylar.csv</a>.</p>
<div class="filters"><button data-f="all" class="on">Tümü (15)</button><button data-f="buyer">Alıcı adayları</button><button data-f="partner">Kanal / partner / mevcut ilişki</button></div>
<div class="cands">{cards}</div>
<p class="note">{esc(EXISTING)}</p>
</section>
""")

# ---------------------------------------------------------------- 9 sinyaller
sig = [
    ("30.11.2026", "Omterra – Saudi Energy 7 yıllık trafo/reaktör çerçevesi + Dammam fabrika genişlemesi", "Kapasite artışı", "yüksek", ["omterra"]),
    ("26.11.2026", "KAHRAMAA – 10 yükleniciyle >QAR 3 milyar şebeke sözleşmesi", "Şebeke yatırımı", "orta-yüksek", ["km_plan"]),
    ("Kas 2026", "Elsewedy Cables Qatar – Semaisma-8 400 kV, işe başlama Ara 2026", "Proje başlangıcı", "orta", ["elsewedy"]),
    ("30.09.2026", "Mercedes-Benz Vitoria – 181 milyon € esnek üretim dönüşümü", "Hat dönüşümü", "orta (akustik kapsam belirsiz)", ["mercedes"]),
    ("24.08.2026", "alfanar – Expo 2030 Riyadh trafo merkezi sözleşmesi (başlık)", "Proje kazanımı", "orta", ["alfanar_tm"]),
    ("24.06.2026", "KAHRAMAA – batı bölgesi QAR 2,2 milyar (Voltage Eng., Best & Betas, L&T, LS Cable)", "Şebeke yatırımı", "yüksek (resmî)", ["km_513"]),
    ("02.03.2026", "Saudi Energy – 380 kV trafo merkezi ihaleleri", "İhale", "orta (arama özeti)", ["sec_380"]),
    ("09.12.2025", "Ford Almussafes – yeni Avrupa stratejisinde rol", "Ürün planı", "düşük", ["ford"]),
    ("11.09.2025", "EIC (WESCOSA/Saudi Transformers) – SEC SAR 785,5 milyon tedarik", "Sözleşme", "orta (15 ay önce)", ["wescosa"]),
    ("21.05.2025", "HMMME – KAEC fabrika temeli, ilk araç Q4 2026", "Yeni tesis", "orta", ["hmmme"]),
    ("18.12.2024", "CEER – Schuler pres atölyesi kurulumu", "Yeni tesis", "orta (2 yıllık)", ["ceer"]),
    ("12.05.2026 / 13.05.2026", "Renault İspanya projeleri durdurdu; Gestamp İspanya dışı büyümeye odaklı", "Olumsuz sinyal", "yüksek", ["renault_es", "gestamp26"]),
]
rows = "".join(f"<tr><td>{a}</td><td>{esc(b)}</td><td>{c}</td><td>{d}</td><td>{cite(k)}</td></tr>" for a, b, c, d, k in sig)
add(f"""
<section id="s9"><h2><span>9</span> Satın alma / proje sinyalleri ve güven düzeyleri</h2>
<p>Sinyaller yatırım veya proje varlığını gösterir; <b>akustik çözüm satın alma niyetinin kanıtı değildir</b>. Güncel sinyal bulunamayan adaylarda (VW Navarra, Audiotec) bu açıkça yazılmıştır.</p>
<div class="tw"><table><thead><tr><th>Tarih</th><th>Sinyal</th><th>Tür</th><th>Güven</th><th>Kaynak</th></tr></thead><tbody>{rows}</tbody></table></div>
</section>
""")

# ---------------------------------------------------------------- 10 ilk temas
add(f"""
<section id="s10"><h2><span>10</span> İlk temas örnekleri (taslak – gönderilmez)</h2>
<p class="note">Bu taslaklar müşteriye gönderilmeden önce PechoM'un onayından geçmelidir. Referans, vaka, görsel ve teknik beyanların (ör. Doha projesi, Fagor) kullanım izni ayrıca alınmalıdır. Taslaklarda kaynaksız ses düşümü, maliyet, garanti, termin veya fiyat iddiası yoktur.</p>
<div class="grid2">
<div class="mail"><h4>Taslak A · Omterra Dammam (trafo OEM) · İngilizce</h4>
<p><b>Subject:</b> Low-noise transformers for the Saudi Energy framework – factory-applied acoustic jacketing</p>
<p>Dear [Name],</p>
<p>I read that Omterra signed a seven-year framework with Saudi Energy and is expanding the Dammam factory. Where specifications call for low-noise power transformers or reactors, noise treatment often has to be decided before manufacturing starts.</p>
<p>PechoM is an acoustic engineering company in Bursa, Türkiye. One of our approaches is acoustic jacketing: project-specific material combinations fixed to the tank surface, which can be applied at the factory where the transformer is built. We also design transformer test rooms and enclosures.</p>
<p>Would a short technical note comparing jacketing and enclosure options for your typical ratings be useful? If so, I would be glad to send it, or to arrange a 20-minute call with our engineering team.</p>
<p>Best regards,<br>[Name] · PechoM</p>
<p class="small">Bağlantı: {cite(['omterra','mant'])} — performans rakamı bilinçli olarak kullanılmadı; PechoM onayıyla teknik notta verilebilir.</p></div>
<div class="mail"><h4>Taslak B · Elsewedy Cables Qatar (EPC) · İngilizce</h4>
<p><b>Subject:</b> Semaisma-8 400 kV – noise assessment at design stage</p>
<p>Dear [Name],</p>
<p>Congratulations on the Semaisma-8 400 kV super substation award from KAHRAMAA. As new residential areas grow around Semaisma, noise at the site boundary may become a design topic.</p>
<p>PechoM provides acoustic measurement, design and supervision for substations, including transformer enclosures and noise barriers, and has delivered transformer enclosure work in Doha [reference to be used only with permission].</p>
<p>If noise criteria are part of the project specification, would a short needs-assessment call with your design team be helpful? We can also share our technical approach in writing first.</p>
<p>Best regards,<br>[Name] · PechoM</p>
<p class="small">Bağlantı: {cite(['elsewedy','kabin','bar'])} — Arapça versiyon PechoM tercihine göre eklenebilir.</p></div>
</div>
<h3>Olumlu yanıt sonrası gereken bilgiler</h3>
<div class="chips">{''.join(f'<span>{x}</span>' for x in ['Saha / ekipman kapsamı (trafo gücü, adet, yerleşim)','Başlangıç ölçümü ve gürültü kriterleri','Hedef performans ve ölçüm noktası','Çizim / veri paylaşımı','Saha ziyareti ve erişim izinleri','Proje takvimi','Uygulanacak standartlar','Sorumluluk sınırları','Montaj / yerel partner','Kabul testi','Garanti kapsamı','Teklif ve sözleşme koşulları'])}</div>
<p class="small">PechoM teyidi olmadan teknik çözüm veya ticari teklif üretilmez.</p>
</section>
""")

# ---------------------------------------------------------------- 11 callypso
flow = [
    ("1", "Pazar / sektör / çözüm / alıcı profiline göre şirket araştırması", "Var (sınırlı): 'Hedef pazarda müşteri araştır' komutu önceden tanımlı aday listesini filtreler", "Apollo + web araştırma entegrasyonu; PechoM segment filtreleri (OEM / şebeke / EPC / tesis)"),
    ("2", "Tesis, ekipman, proje ve karar verici bilgilerinin kaynaklarla incelenmesi", "Yok", "Kaynak URL + yayın tarihi + kontrol tarihi alanları; sinyal kaydı"),
    ("3", "Sinyal ↔ PechoM çözümü eşleşmesinin kaydı", "Kısmi: aday durumları (Aday → Listede → Taslak → Temas → Yanıt → Fırsat)", "Çözüm etiketi (mantolama/kabin/bariyer/haritalama/test odası), güven düzeyi"),
    ("4", "İnsan onayına sunulan kişiselleştirilmiş ilk temas", "Var: taslaklar 'Onaylar' ekranında onay bekler", "PechoM'a özel şablon; referans izni kontrol kutusu"),
    ("5", "Teknik soru / proje talebi / saha incelemesi / partnerlik sınıflandırması", "Kısmi: gelen talep inceleme akışı (ürün siparişi örneği)", "Proje bazlı talep tipleri"),
    ("6", "Eksik teknik/ticari bilgilerin belirlenmesi, uzman onayına yönlendirme", "Kısmi: eksik bilgi sorusu (model, teslimat şehri)", "Akustik veri kontrol listesi (Bölüm 10); mühendis onay adımı"),
    ("7", "Onaylı kapsamla teklif hazırlama desteği", "Demo katalog fiyatıyla teklif hesaplar", "Katalog fiyatı yerine proje kapsamı; fiyat/termin yalnızca PechoM girişiyle"),
    ("8", "Teklif, toplantı, saha ziyareti sonrası takip", "Var: yanıtsız teklif takibi ve takip taslağı", "Toplantı/saha ziyareti tetikleyicileri"),
    ("9", "Fırsat aşaması ve ölçülebilir sonuç takibi", "Kısmi: genel bakış sayaçları", "CRM entegrasyonu (PechoM'un kullandığı sistem teyit edilmeli)"),
]
rows = "".join(f"<tr><td>{a}</td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>" for a, b, c, d in flow)
add(f"""
<section id="s11"><h2><span>11</span> Callypso Export Agent demo akışının PechoM'a uyumu</h2>
<p><b>Demo hakkında doğrulanan durum</b> ({CHECK}) {cite(['demo'])}: Demo, kurgusal bir şirket (<i>Atlas Office Furniture</i>, İnegöl) ve kurgusal müşteri/teklif verisiyle çalışıyor. Arayüzde ve kodda "Bu demo gerçek bir yapay zekâ modeline bağlı değil; yalnızca tanımlı demo komutlarını çalıştırabilirim" ve "Demo gönderimi tamamlandı; gerçek e-posta gönderilmedi" ifadeleri yer alıyor. Demo <b>gerçek müşteri araştırması, CRM entegrasyonu, teknik teklif, e-posta gönderimi veya otomatik takip yapmıyor</b>; akışı göstermek içindir. Demo verileri PechoM verisi değildir.</p>
<div class="tw"><table><thead><tr><th>#</th><th>PechoM için gereken adım</th><th>Demoda bugün</th><th>PechoM uyarlaması / gereken entegrasyon</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="card"><h4>İnsan onayı korunacak noktalar</h4><p>Müşteriye giden her mesaj · teknik çözüm önerisi · performans/garanti beyanı · fiyat · kapsam · termin · partner taahhüdü · sözleşme öncesi tüm adımlar. Ajan taslak hazırlar ve hatırlatır; karar ve gönderim PechoM ekibindedir.</p></div>
<p class="small">Uyum değerlendirmesi {tag('H')}: Demo ürün/katalog satışına göre kurgulanmış; PechoM'un proje bazlı satışında "teklif" adımı mühendislik çalışmasına bağlı olduğundan en büyük uyarlama 5–7. adımlarda gerekir.</p>
</section>
""")

# ---------------------------------------------------------------- 12 sorular
qs = [
    ("Örnek çalışmada öncelik verilmesini istediğiniz çözüm alanı hangisi: enerji/trafo (mantolama, kabin, bariyer), üretim hatları, test-kontrol odaları veya başka bir alan mı?", "Pazar ve aday seçiminin tamamı buna bağlı; bu çalışmada iki alan varsayımla seçildi."),
    ("Haberlerde Katar, İspanya, İtalya, Danimarka ve Kore temsilciliği görülüyor. Bunların dışında büyümek istediğiniz veya kapsam dışı tuttuğunuz ülkeler hangileri?", "Önerilen üç pazar hipotezini doğrulamak ya da değiştirmek için."),
    ("Yurt dışında proje kazanımında doğrudan son kullanıcı mı, OEM (trafo/pres üreticisi) mi, EPC/yüklenici mi, yerel partner mi öncelikli?", "Aday listesinin alıcı/kanal dengesini belirler."),
    ("Hangi adımları yurt dışında sunabiliyorsunuz: uzaktan mühendislik, yerinde ölçüm, üretim/tedarik, montaj, süpervizörlük, satış sonrası destek?", "Hangi pazara ve proje tipine teklif verilebileceğini belirler."),
    ("Referans listesi ve haberlerdeki vakalardan (Doha, Fagor, Schuler vb.) hangileri, hangi kapsamda dış pazarda paylaşılabilir? Teknik föy ve performans dokümanları var mı?", "İlk temas mesajlarında hangi kanıtın kullanılabileceğini belirler."),
    ("Omterra, Schuler ve Hitachi Energy gibi gruplarla mevcut ilişkilerin hesap sahibi kim; bu grupların başka ülke birimlerine temas uygun mu?", "Mevcut ilişkilerle çakışan bir yeni müşteri temasını önlemek için."),
    ("Yeni fırsatlar, teknik talepler, teklifler ve takipler bugün nasıl yönetiliyor (CRM, e-posta, tablo)? Nerede görünürlük kaybı yaşanıyor?", "Callypso akışının hangi adımlarının değer katacağını ve entegrasyon ihtiyacını belirler."),
    ("Bu örnek çalışmanın faydalı olduğunu gösterecek çıktı ne olur: doğrulanmış aday firmalar, belirli ülke/segment analizi, ilk temas örneği veya pilot kapsamı?", "Pilotun başarı tanımını birlikte netleştirmek için."),
]
li = "".join(f"<li><b>{esc(q)}</b><br><span class='muted'>Neden: {esc(w)}</span></li>" for q, w in qs)
add(f"""
<section id="s12"><h2><span>12</span> İlk görüşme için öncelikli sorular</h2>
<ol class="qs">{li}</ol>
<p class="note"><b>Konşimento sorusu gündeme gelirse:</b> Örnek analizde konşimento/sevkiyat kayıtları kullanılmıyor; şirketler, profesyonel karar vericiler ve kamuya açık proje sinyalleri Apollo ve açık kurumsal kaynaklarla araştırılıyor.</p>
</section>
""")

# ---------------------------------------------------------------- 13 pilot
add(f"""
<section id="s13"><h2><span>13</span> Sınırlı pilot önerisi ve başarı ölçütleri</h2>
<p>Başlangıç verisi olmadan toplantı, gelir, proje kazanımı veya dönüşüm hedefi belirlenmemiştir. Pilot kapsamı, PechoM'un kapasitesi ve satış süreci öğrenildikten sonra birlikte netleştirilmelidir.</p>
<div class="grid2">
<div class="card"><h4>Önerilen çerçeve {tag('H')}</h4><ul>
<li><b>Kapsam:</b> 1 pazar × 1 çözüm alanı (ör. Suudi Arabistan × trafo OEM/EPC'leri için mantolama/kabin)</li>
<li><b>Süre:</b> PechoM ile belirlenecek kısa bir dönem</li>
<li><b>Adımlar:</b> aday doğrulama (Apollo + kaynak) → PechoM onaylı mesaj şablonu → insan onaylı temas → talep sınıflandırma ve takip</li>
<li><b>Hariç:</b> otomatik gönderim, fiyat/teknik beyan üretimi</li>
</ul></div>
<div class="card"><h4>Ölçülebilir göstergeler</h4><ul>
<li>Ölçütleri karşılayan, kaynakları doğrulanmış aday şirket sayısı</li>
<li>Doğru karar verici fonksiyonunun bulunma oranı</li>
<li>Kaynakla doğrulanmış proje/yatırım sinyali olan firma sayısı</li>
<li>İnsan onayından geçen kişiselleştirilmiş taslak sayısı</li>
<li>Yanıt, teknik toplantı, ihtiyaç değerlendirmesi, saha ziyareti ve proje talebi sayısı</li>
<li>Teknik/ticari bilgi eksikliği nedeniyle bekleyen fırsatların görünürlüğü</li>
<li>Takiplerin zamanında yapılma ve fırsat aşamasının güncel tutulma oranı</li>
</ul></div>
</div>
</section>
""")

# ---------------------------------------------------------------- 14 kaynakça
# remaining keys not cited yet but relevant
for k in ["home", "es", "uh", "tk", "hab", "n_doha", "n_cpd", "n_dubai", "n_ge", "n_sgb", "n_mantmak", "n_fabrika", "demo", "noise_ksa", "omterra_rebrand", "eu_noise", "km_tender", "renault_es"]:
    if k not in order:
        order.append(k)
li = "".join(f'<li id="k{i}"><a href="{SRC[k][0]}" target="_blank" rel="noopener">{esc(SRC[k][1])}</a> <span class="muted">· yayın: {esc(SRC[k][2])} · kontrol: {CHECK}</span></li>' for i, k in enumerate(order, 1))
add(f"""
<section id="s14"><h2><span>14</span> Kaynakça</h2>
<p class="small">Tüm bağlantılar {CHECK} tarihinde kontrol edildi. "—" yayın tarihi olmayan kurumsal sayfaları gösterir.</p>
<ol class="refs">{li}</ol>
</section>
</main>
<footer class="wrap"><p>Hazırlayan: Callypso · PechoM için örnek analiz · {CHECK}. Bu doküman müşteri ile paylaşım amaçlı bir ön çalışmadır; satış, proje veya gelir sonucu garantisi vermez.</p></footer>
""")

CSS = """
:root{--ink:#14202b;--mut:#5d6b78;--bg:#f5f6f4;--card:#fff;--line:#dfe3e0;--acc:#0f6e63;--acc2:#e7f2ef;--warn:#9a5b00}
*{box-sizing:border-box}body{margin:0;font:15.5px/1.6 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}
.hero{background:linear-gradient(135deg,#0d2a33,#0f6e63);color:#fff;padding:56px 0 40px}
.hero h1{font-size:34px;line-height:1.2;margin:8px 0 14px;max-width:880px}.lead{max-width:860px;opacity:.92}
.eyebrow{text-transform:uppercase;letter-spacing:.08em;font-size:12px;opacity:.8;margin:0}
.legend{margin-top:16px}.legend .tag{margin-right:6px}
.toc{display:flex;flex-wrap:wrap;gap:6px;padding:14px 22px;position:sticky;top:0;background:rgba(245,246,244,.96);backdrop-filter:blur(6px);z-index:5;border-bottom:1px solid var(--line)}
.toc a{font-size:12.5px;color:var(--ink);text-decoration:none;padding:4px 9px;border:1px solid var(--line);border-radius:20px;background:#fff}.toc a:hover{border-color:var(--acc)}
section{padding:34px 0 10px;border-bottom:1px solid var(--line)}
h2{font-size:24px;margin:0 0 14px;display:flex;align-items:center;gap:10px}h2 span{background:var(--acc);color:#fff;border-radius:8px;font-size:14px;width:30px;height:30px;display:inline-flex;align-items:center;justify-content:center}
h3{font-size:17px;margin:0}h4{margin:0 0 8px;font-size:15px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:14px;margin:14px 0}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:14px 0}
.card,.market,.mail,.cand{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.card.accent{border-top:4px solid var(--acc)}.card ul,.market ul{padding-left:18px;margin:6px 0}
.note{background:#fff8e8;border-left:4px solid #e0a100;padding:10px 14px;border-radius:6px}
.small{font-size:13px;color:var(--mut)}.muted{color:var(--mut);font-size:13px}
.tag{display:inline-block;font-size:11px;font-weight:600;padding:2px 8px;border-radius:10px;white-space:nowrap;vertical-align:middle}
.t-ok{background:#dff3e6;color:#17663a}.t-cl{background:#e6eefb;color:#234d91}.t-hy{background:#f3e9fb;color:#6b2f91}.t-q{background:#fdebd9;color:#924b0a}
.tw{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:12px}
table{border-collapse:collapse;width:100%;font-size:13.5px}th,td{text-align:left;vertical-align:top;padding:9px 11px;border-bottom:1px solid var(--line)}th{background:#eef2f0;font-size:12.5px;position:sticky;top:0}
.cite{font-size:11px;text-decoration:none;color:var(--acc);margin-left:2px;vertical-align:super}
.obs li{margin-bottom:8px}
.market{margin:14px 0}.mh{display:flex;gap:12px;align-items:center;margin-bottom:6px}.mh p{margin:2px 0 0;color:var(--mut);font-size:13.5px}
.rank{background:var(--acc);color:#fff;font-weight:700;border-radius:50%;width:36px;height:36px;display:flex;align-items:center;justify-content:center;font-size:17px;flex:none}
.filters{display:flex;gap:8px;margin:10px 0 14px;flex-wrap:wrap}.filters button{border:1px solid var(--line);background:#fff;border-radius:20px;padding:6px 14px;cursor:pointer;font:inherit;font-size:13px}.filters button.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.cands{display:grid;grid-template-columns:repeat(auto-fit,minmax(470px,1fr));gap:14px}
.cand.partner{border-left:4px solid #8a63b8}.cand.buyer{border-left:4px solid var(--acc)}
.ch{display:flex;gap:12px;align-items:flex-start}.ch>div{flex:1}.ch p{margin:3px 0 0;font-size:13px;color:var(--mut)}
.no{font-weight:700;color:var(--mut);font-size:13px;padding-top:2px}
.pill{background:var(--acc2);color:var(--acc);padding:1px 8px;border-radius:10px;font-size:12px}
.score{font-weight:700;border-radius:8px;padding:4px 9px;font-size:13px;flex:none}.s5,.s4{background:#dff3e6;color:#17663a}.s3{background:#fff2cc;color:#7a5a00}.s2,.s1{background:#f6e0e0;color:#8a2a2a}
dl{display:grid;grid-template-columns:150px 1fr;gap:5px 12px;margin:12px 0 0;font-size:13.5px}dt{color:var(--mut);font-weight:600}dd{margin:0}
.mail{font-size:14px}.mail p{margin:7px 0}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips span{background:#fff;border:1px solid var(--line);border-radius:16px;padding:4px 11px;font-size:13px}
.qs li{margin-bottom:12px}.refs{font-size:13.5px}.refs li{margin-bottom:5px}.refs a{color:var(--ink)}
footer{padding:26px 22px 50px;color:var(--mut);font-size:13px}
@media(max-width:620px){.cands{grid-template-columns:1fr}dl{grid-template-columns:1fr}.hero h1{font-size:26px}}
@media print{.toc,.filters{display:none}.cand,.card,.market{break-inside:avoid}}
"""
JS = """document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.filters button').forEach(x=>x.classList.remove('on'));b.classList.add('on');const f=b.dataset.f;document.querySelectorAll('.cand').forEach(c=>c.style.display=(f==='all'||c.dataset.kind===f)?'':'none')});"""

page = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>PechoM × Callypso – Uluslararası Müşteri Bulma Örnek Analizi</title>
<style>{CSS}</style></head><body>
{''.join(S)}
<script>{JS}</script></body></html>"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

strip = lambda s: re.sub(r"<[^>]+>", "", s)
with open(os.path.join(OUT, "adaylar.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["No", "Şirket", "Ülke/Şehir", "Tür", "Resmî site", "Faaliyet", "PechoM eşleşmesi (hipotez)", "Güncel sinyal", "Not", "Karar verici fonksiyonu", "Uygunluk (1-5)", "Güven", "Kaynaklar", "Kontrol tarihi"])
    for i, c in enumerate(CANDS, 1):
        w.writerow([i, c["n"], c["c"], c["t"], c["web"] or "doğrulanmadı", strip(c["act"]), strip(c["fit"]), strip(c["sig"]), strip(c["note"]), c["dm"], c["score"], c["conf"], " | ".join(SRC[k][0] for k in c["src"]), CHECK])
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
print("ok", len(page), "kaynak:", len(order))
