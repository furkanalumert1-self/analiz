import csv,json,os
OUT='/home/user/analiz/ai-altyapi-firsat'
D='2026-12-06'
st=json.load(open('url_status.json'))
def vs(u):
    if not u: return 'Yok'
    c=st.get(u,['?'])[0]
    return {'200':'Erişildi (200)','302':'Erişildi (yönlendirme)','403':'Site mevcut, bot engeli (403)','404':'Sayfa bulunamadı (404)','000':'Bu ortamdan erişilemedi'}.get(c,c)
# ---------------- GLOBAL BUYERS
exec(open('buyers_seed.py').read())
rows=[]
for i,b in enumerate(B,1):
    name,country,cat,web,tier,prods,evid,sup,contact,pot=b
    sup_ok = sup if sup and st.get(sup,['?'])[0] in('200','403','302') else ''
    con_ok = contact if contact and st.get(contact,['?'])[0] in('200','403','302') else ''
    rows.append({'id':i,'firma':name,'ulke':country,'kategori':cat,'tedarik_zinciri_seviyesi':tier,'web':web,'web_dogrulama':vs(web),
      'potansiyel_urunler':prods,'ihtiyac_kaniti':evid,
      'tedarikci_basvuru_sayfasi':sup_ok or 'Doğrulanamadı','kurumsal_iletisim_sayfasi':con_ok or ('Ana sayfa üzerinden: '+web),
      'hedef_departmanlar':'Procurement / Strategic Sourcing; Mechanical / Hardware Engineering' if 'OEM' in tier or 'ODM' in tier or 'EMS' in tier else ('Purchasing; Product Engineering' if 'altyapı' in tier or 'soğutma' in tier or 'bileşen' in tier or 'aksesuar' in tier else 'Purchasing / Operations'),
      'tahmini_satis_potansiyeli':pot,
      'orta_olcek_ilk_musteri_adayi':'Evet' if ('ilk müşteri' in pot or tier.startswith('Tier-3') or 'orta ölçek' in pot) else 'Hayır',
      'kaynak_url':web+(' ; '+sup_ok if sup_ok else ''),'erisim_tarihi':D,
      'not':'Büyük OEM: veri merkezi yatırımı ray alımı anlamına gelmez; raylar çoğunlukla ODM/King Slide üzerinden tedarik edilir.' if tier in('Tier-1 OEM',) else ''})
with open(f'{OUT}/GLOBAL_BUYERS.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('buyers',len(rows))
