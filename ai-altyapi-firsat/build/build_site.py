import markdown,csv,html,shutil,os,json
R='/home/user/analiz/ai-altyapi-firsat'; S=f'{R}/site'
shutil.rmtree(S,ignore_errors=True); os.makedirs(f'{S}/files')
FILES=['AI_INFRASTRUCTURE_OPPORTUNITY_REPORT.md','SERVER_RAIL_FEASIBILITY.md','KING_SLIDE_COMPETITOR_ANALYSIS.md','PATENT_AND_CERTIFICATION_REPORT.md','ACTION_PLAN_90_DAYS.md','RFQ_TEMPLATE.md','OUTREACH_TEMPLATES.md','APIFY_USAGE_AND_COST.md',
'TURKEY_MANUFACTURERS.csv','GLOBAL_BUYERS.csv','GLOBAL_COMPETITORS.csv','AI_COMPONENT_OPPORTUNITIES.csv','SOURCES_AND_EVIDENCE.csv','INVESTMENT_AND_COST_MODEL.xlsx']
for f in FILES: shutil.copy(f'{R}/{f}',f'{S}/files/{f}')
shutil.copy(f'{R}/data/COMTRADE_ASIA_SHARE_2024_2025.csv',f'{S}/files/COMTRADE_ASIA_SHARE_2024_2025.csv')
PAGES=[('rapor','Ana rapor','AI_INFRASTRUCTURE_OPPORTUNITY_REPORT.md'),('ray','Ray fizibilitesi','SERVER_RAIL_FEASIBILITY.md'),('kingslide','King Slide analizi','KING_SLIDE_COMPETITOR_ANALYSIS.md'),('patent','Patent & sertifika','PATENT_AND_CERTIFICATION_REPORT.md'),('plan','90 günlük plan','ACTION_PLAN_90_DAYS.md'),('rfq','RFQ şablonu','RFQ_TEMPLATE.md'),('outreach','İletişim şablonları','OUTREACH_TEMPLATES.md'),('apify','Apify kullanımı','APIFY_USAGE_AND_COST.md')]
TABLES=[('tr','Türk üreticiler (43)','TURKEY_MANUFACTURERS.csv'),('alici','Küresel alıcılar (126)','GLOBAL_BUYERS.csv'),('rakip','Küresel rakipler (26)','GLOBAL_COMPETITORS.csv'),('urun','60 ürün puanlaması','AI_COMPONENT_OPPORTUNITIES.csv'),('kaynak','Kaynaklar (44)','SOURCES_AND_EVIDENCE.csv'),('comtrade','Comtrade Asya payı','COMTRADE_ASIA_SHARE_2024_2025.csv')]
def md(p):
    t=open(f'{R}/{p}',encoding='utf-8').read()
    h=markdown.markdown(t,extensions=['tables','sane_lists'])
    return h.replace('<a href="http','<a target="_blank" rel="noopener" href="http')
def tbl(p):
    path=f'{S}/files/{p}'
    rows=list(csv.reader(open(path,encoding='utf-8-sig')))
    def cell(v):
        v=v.strip()
        if v.startswith('http'):
            parts=[x.strip() for x in v.replace(' ; ',';').split(';') if x.strip()]
            return ' '.join(f'<a target="_blank" rel="noopener" href="{html.escape(x)}">{html.escape(x.split("//")[-1][:40])}</a>' for x in parts)
        return html.escape(v)
    out=['<input class="flt" placeholder="Tabloda ara / filtrele…" oninput="flt(this)"><div class="tw"><table class="dt"><thead><tr>']
    out+= [f'<th onclick="srt(this,{i})">{html.escape(c)}</th>' for i,c in enumerate(rows[0])]
    out.append('</tr></thead><tbody>')
    for r in rows[1:]: out.append('<tr>'+''.join(f'<td>{cell(v)}</td>' for v in r)+'</tr>')
    out.append('</tbody></table></div>')
    return ''.join(out)
nav=''.join(f'<a href="#{k}" data-k="{k}">{n}</a>' for k,n,_ in PAGES)+'<div class="sep">Veri tabloları</div>'+''.join(f'<a href="#{k}" data-k="{k}">{n}</a>' for k,n,_ in TABLES)+'<a href="#dosya" data-k="dosya">İndirilebilir dosyalar</a>'
secs=''.join(f'<section id="s-{k}" class="md">{md(p)}<p class="dl"><a href="files/{p}" download>⬇ {p}</a></p></section>' for k,_,p in PAGES)
secs+=''.join(f'<section id="s-{k}"><h1>{n}</h1><p class="dl"><a href="files/{p}" download>⬇ {p}</a> · Başlığa tıklayarak sıralayın.</p>{tbl(p)}</section>' for k,n,p in TABLES)
dl=''.join(f'<li><a href="files/{f}" download>{f}</a></li>' for f in FILES+['COMTRADE_ASIA_SHARE_2024_2025.csv'])
secs+=f'<section id="s-dosya"><h1>İndirilebilir dosyalar</h1><ul class="files">{dl}</ul><p>Excel modelinde sarı hücreler düzenlenebilir varsayımlardır; tüm maliyetler tahmindir.</p></section>'
CSS='''
:root{--bg:#f7f7f5;--fg:#1d1d1f;--mut:#666;--ac:#0b5cad;--bd:#e2e2de;--side:#14202e}
*{box-sizing:border-box}body{margin:0;font:15px/1.55 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;color:var(--fg);background:var(--bg);display:flex;min-height:100vh}
nav{width:250px;flex:none;background:var(--side);color:#cfd8e3;padding:18px 0;position:sticky;top:0;height:100vh;overflow:auto}
nav .brand{padding:0 18px 14px;font-weight:700;color:#fff;font-size:15px;line-height:1.3}nav .brand small{display:block;font-weight:400;color:#8fa3b8;font-size:12px;margin-top:4px}
nav a{display:block;padding:7px 18px;color:#cfd8e3;text-decoration:none;font-size:14px}nav a:hover,nav a.on{background:#22344a;color:#fff}
nav .sep{padding:14px 18px 4px;font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:#7f93a8}
main{flex:1;min-width:0;padding:28px 40px 80px;max-width:1400px}
section{display:none}section.on{display:block}
.md{max-width:980px}h1{font-size:26px;margin:.2em 0 .6em}h2{font-size:20px;margin-top:1.8em;border-bottom:1px solid var(--bd);padding-bottom:6px}h3{font-size:17px}
table{border-collapse:collapse;margin:12px 0;font-size:13.5px;background:#fff}th,td{border:1px solid var(--bd);padding:6px 9px;text-align:left;vertical-align:top}th{background:#eef1f5}
blockquote{margin:12px 0;padding:10px 14px;background:#fff8e1;border-left:4px solid #e0a800;color:#4a3b00}
code{background:#eceae4;padding:1px 5px;border-radius:4px;font-size:13px}a{color:var(--ac)}
.dl{font-size:13px;color:var(--mut)}.tw{overflow:auto;max-height:78vh;border:1px solid var(--bd)}.dt{margin:0;font-size:12.5px}.dt th{position:sticky;top:0;cursor:pointer;white-space:nowrap}.dt td{max-width:340px}
.flt{width:100%;max-width:420px;padding:8px 10px;border:1px solid var(--bd);border-radius:6px;margin:6px 0 10px;font-size:14px}
.files li{margin:6px 0}
@media(max-width:820px){body{display:block}nav{width:auto;height:auto;position:static}main{padding:18px}}
'''
JS='''
function show(){var k=(location.hash||'#rapor').slice(1);var s=document.getElementById('s-'+k)||document.getElementById('s-rapor');
document.querySelectorAll('section').forEach(e=>e.classList.remove('on'));s.classList.add('on');
document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.k===s.id.slice(2)));window.scrollTo(0,0)}
window.addEventListener('hashchange',show);show();
function flt(i){var q=i.value.toLowerCase();i.nextElementSibling.querySelectorAll('tbody tr').forEach(r=>r.style.display=r.textContent.toLowerCase().includes(q)?'':'none')}
function srt(th,c){var tb=th.closest('table').tBodies[0],rs=[...tb.rows],d=th.dataset.d==='1'?-1:1;th.dataset.d=d===1?'1':'0';
rs.sort((a,b)=>{var x=a.cells[c].textContent.trim(),y=b.cells[c].textContent.trim(),nx=parseFloat(x.replace(',','.')),ny=parseFloat(y.replace(',','.'));
return(!isNaN(nx)&&!isNaN(ny)?nx-ny:x.localeCompare(y,'tr'))*d});rs.forEach(r=>tb.appendChild(r))}
'''
H=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>AI Altyapısı Tedarik Zinciri – Türkiye Fırsat Araştırması</title><style>{CSS}</style></head><body>
<nav><div class="brand">AI Altyapı Tedarik Zinciri<small>Türkiye üretim & ihracat fırsatı · 2026-12-06</small></div>{nav}</nav>
<main>{secs}</main><script>{JS}</script></body></html>'''
open(f'{S}/index.html','w',encoding='utf-8').write(H)
open(f'{S}/robots.txt','w').write('User-agent: *\nDisallow: /\n')
json.dump({"headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex, nofollow"}]}]},open(f'{S}/vercel.json','w'))
print(os.path.getsize(f'{S}/index.html'))
