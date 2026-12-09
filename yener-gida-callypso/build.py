"""Build site/index.html from the Markdown analysis."""
import markdown, re, shutil, pathlib
here = pathlib.Path(__file__).parent
md = (here / "Yener_Gida_HS33029090_Ihracat_Musteri_Analizi.md").read_text(encoding="utf-8")
body = markdown.markdown(md, extensions=["tables", "toc", "sane_lists"])
body = re.sub(r"<table>", '<div class="tbl"><table>', body).replace("</table>", "</table></div>")
tags = {"[Doğrulandı]": "t-ver", "[Çıkarım]": "t-asm", "[Öneri]": "t-rec", "[Teyit]": "t-gap", "[Not]": "t-rec"}
for k, c in tags.items():
    body = body.replace(k, f'<span class="tag {c}">{k[1:-1]}</span>')
body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
labels = ["Özet","Yener Gıda","HS kodu","Pazar verisi","3 hedef pazar","Alıcı profilleri","Yöntem","16 firma","Karar vericiler","Sinyaller","Puanlama","İlk 5 firma","E-postalar","Callypso uyarlaması","Gereksinimler","Sorular","Pilot","Sonraki adımlar","Kaynaklar"]
ids = re.findall(r'<h2 id="([^"]+)">', body)
toc = "".join(f'<a href="#{i}">{n+1} {labels[n]}</a>' for n, i in enumerate(ids))
css = (here / "style.css").read_text()
html = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Yener Gıda × Callypso — HS 33029090 İhracat Müşteri Analizi</title><style>{css}</style></head>
<body><header class="hero"><div class="wrap"><div class="eyebrow">Callypso · HS 33029090 örnek çalışma</div>
<h1>Yener Gıda için yurt dışı alıcı araştırması</h1>
<p>Koku verici karışımlar (HS 33029090) için pazar analizi, resmi kaynaklarla doğrulanmış 16 potansiyel alıcı, karar vericiler, satın alma sinyalleri, ilk temas taslakları ve 30 günlük pilot önerisi.</p>
<div class="meta">Araştırma tarihi: 9 Aralık 2026 · Hedef pazarlar ve firmalar Yener Gıda onayı bekleyen önerilerdir · İndir: <a href="Yener_Gida_HS33029090_Ihracat_Musteri_Analizi.md">Markdown analiz</a> · <a href="Yener_Gida_HS33029090_Potansiyel_Musteriler.csv">Potansiyel müşteriler (CSV)</a></div></div></header>
<nav class="toc"><div class="wrap">{toc}</div></nav>
<main class="wrap">{body}</main>
<footer class="wrap">Callypso · Bu sayfa Yener Gıda ile paylaşılmak üzere hazırlanmış ön çalışmadır. Firmalar doğrulanmış müşteri veya ithalatçı değildir. E-posta taslakları gönderilmemiştir.</footer>
</body></html>"""
site = here / "site"
(site / "index.html").write_text(html, encoding="utf-8")
for f in ["Yener_Gida_HS33029090_Ihracat_Musteri_Analizi.md", "Yener_Gida_HS33029090_Potansiyel_Musteriler.csv"]:
    shutil.copy(here / f, site / f)
print("ok", len(html))
