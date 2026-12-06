import json,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
exec(open('buyers_seed.py').read())
urls=set()
for b in B:
    for u in (b[3],b[7],b[8]):
        if u: urls.add(u)
def chk(u):
    try:
        r=subprocess.run(['curl','-s','-L','-o','/dev/null','-m','25','-A','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36','-w','%{http_code} %{url_effective}',u],capture_output=True,text=True,timeout=40)
        c,eff=(r.stdout.split(' ',1)+[''])[:2]
    except Exception: c,eff='000',''
    return u,c,eff
with ThreadPoolExecutor(16) as ex: res=list(ex.map(chk,sorted(urls)))
json.dump({u:[c,e] for u,c,e in res},open('url_status.json','w'),indent=0)
from collections import Counter;print(Counter(c for _,c,_ in res))
for u,c,e in res:
    if c not in('200',): print(c,u,'->',e[:80])
