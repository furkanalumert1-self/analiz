from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
OUT='/home/user/analiz/ai-altyapi-firsat/INVESTMENT_AND_COST_MODEL.xlsx'
wb=Workbook()
B=Font(bold=True); IN=PatternFill('solid',fgColor='FFF2CC'); HD=PatternFill('solid',fgColor='D9E1F2')
def hdr(ws,row,vals):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v);c.font=B;c.fill=HD;c.alignment=Alignment(wrap_text=True)
# ---------- Assumptions
ws=wb.active; ws.title='Varsayimlar'
ws['A1']='VARSAYIMLAR – sarı hücreler düzenlenebilir. TÜM DEĞERLER TAHMİNDİR (doğrulanmış teklif değildir). Erişim/hazırlık: 2026-12-06';ws['A1'].font=B
hdr(ws,3,['Parametre','Değer','Birim','Not / kaynak'])
P=[('steel','Soğuk haddelenmiş çelik (SPCC/DC01)',0.85,'USD/kg','Tahmin; tedarikçi teklifi ile güncelleyin'),
('hsla','HSLA / yüksek mukavemetli çelik',0.95,'USD/kg','Tahmin'),
('stainless','Paslanmaz 304 sac/boru',3.2,'USD/kg','Tahmin'),
('copper','Bakır (C110)',11.5,'USD/kg','Tahmin; LME ile güncelleyin'),
('labor','Montaj işçiliği (yüklü)',9,'USD/saat','TR tahmini'),
('mh','Pres/CNC makine-saat ücreti',35,'USD/saat','Fason tahmini'),
('plate','Zn kaplama',0.45,'USD/kg','Tahmin'),
('znni','ZnNi kaplama',0.9,'USD/kg','Tahmin'),
('ht','Isıl işlem',0.6,'USD/kg','Tahmin'),
('scrap','Fire / hurda oranı',0.08,'oran','Tahmin'),
('warranty','Garanti karşılığı',0.01,'satış oranı','Tahmin'),
('overhead','Genel üretim gideri (malzeme+işlem üzerine)',0.10,'oran','Tahmin'),
('years','Kalıp amortisman süresi',3,'yıl','Varsayım'),
('tool1','Kalıp/fikstür – P1 standart ray',90000,'USD','Tahmin; kalıphane teklifi şart'),
('tool2','Kalıp/fikstür – P2 ağır GPU rayı',160000,'USD','Tahmin'),
('tool3','Kalıp/fikstür – P3 sıvı soğutmalı AI rayı',260000,'USD','Tahmin'),
('test1','Yıllık test/doğrulama programı – P1',8000,'USD/yıl','Tahmin (yük, çevrim, tuz testi)'),
('test2','Yıllık test programı – P2',15000,'USD/yıl','Tahmin'),
('test3','Yıllık test programı – P3',30000,'USD/yıl','Tahmin'),
('log1','Lojistik TR→AB – P1',1.0,'USD/set','Tahmin (parsiyel kara/deniz)'),
('log2','Lojistik – P2',1.8,'USD/set','Tahmin'),
('log3','Lojistik – P3',3.0,'USD/set','Tahmin'),
('price1','Hedef satış fiyatı P1 (toptan/OEM)',24,'USD/set','Hipotez; Çin liste ~25 USD/set (made-in-china)'),
('price2','Hedef satış fiyatı P2',65,'USD/set','Hipotez'),
('price3','Hedef satış fiyatı P3',150,'USD/set','Hipotez; kamuya açık OEM fiyatı yok'),
('opex','Aylık sabit gider (yalın şirket)',4000,'USD/ay','Tahmin: 1 kişi + ofis + yazılım + numune'),
('tax','Kurumlar vergisi',0.25,'oran','TR 2026 genel oran varsayımı – mali müşavirle teyit'),
('target','Hedef aylık net kâr',10000,'USD/ay','Kullanıcı hedefi'),
('vf1','Malzeme alım çarpanı @1.000 set',1.15,'x','Düşük hacim primi'),
('vf2','Malzeme alım çarpanı @10.000 set',1.05,'x',''),
('vf3','Malzeme alım çarpanı @50.000 set',1.00,'x',''),
('vf4','Malzeme alım çarpanı @100.000 set',0.97,'x',''),
]
REF={}
for i,(k,n,v,u,note) in enumerate(P,4):
    ws.cell(i,1,n);c=ws.cell(i,2,v);c.fill=IN;ws.cell(i,3,u);ws.cell(i,4,note)
    REF[k]=f"Varsayimlar!$B${i}"
r=len(P)+5
ws.cell(r,1,'Yıllık hacimler (set = sol+sağ ray)').font=B
VOL=[1000,10000,50000,100000]
for j,v in enumerate(VOL):
    ws.cell(r+1+j,1,f'Hacim {j+1}');c=ws.cell(r+1+j,2,v);c.fill=IN;ws.cell(r+1+j,3,'set/yıl')
    REF[f'v{j}']=f"Varsayimlar!$B${r+1+j}"
for col,w in zip('ABCD',[48,14,14,60]): ws.column_dimensions[col].width=w
# ---------- BOM sheets
ASM={1:[14,10,7,6],2:[22,16,12,10],3:[32,24,18,15]}
BOM={
1:dict(name='P1 Standart bilyalı sunucu rayı (1U/2U, ~30–45 kg sınıfı)',mat='steel',rail=2.4,brk=0.6,balls=(160,0.004),ret=(4,0.08),lock=(2,0.45),align=(0,0),fast=0.35,htkg=0,coat='plate',press=3,cnc=0.5,qc=1.5,test=0.2,pack=0.9),
2:dict(name='P2 Ağır GPU sunucu rayı (≥70 kg sınıfı)',mat='steel',rail=4.6,brk=1.2,balls=(320,0.005),ret=(6,0.12),lock=(2,0.9),align=(0,0),fast=0.6,htkg=2.0,coat='plate',press=5,cnc=1.5,qc=3,test=0.6,pack=1.6),
3:dict(name='P3 Yüksek kapasiteli sıvı soğutmalı AI raf rayı',mat='hsla',rail=5.8,brk=1.6,balls=(420,0.006),ret=(8,0.15),lock=(2,2.0),align=(2,1.5),fast=0.9,htkg=2.5,coat='znni',press=7,cnc=3,qc=5,test=1.5,pack=2.5),
}
CELLS={}
for p,b in BOM.items():
    s=wb.create_sheet(f'BOM_P{p}')
    s['A1']=b['name']+' – set başı maliyet (USD). Formüller Varsayimlar sayfasına bağlıdır. TAHMİN.';s['A1'].font=B
    hdr(s,3,['Kalem','Miktar','Birim','Birim fiyat / oran','@ '+'1.000','@ 10.000','@ 50.000','@ 100.000','Tür'])
    for j in range(4): s.cell(4,5+j,f'={REF[f"v{j}"]}').font=Font(italic=True)
    s.cell(4,1,'Yıllık hacim (set)')
    rows=[]
    def add(name,qty,unit,price,kind,formula):
        rows.append((name,qty,unit,price,kind,formula))
    vf=[REF['vf1'],REF['vf2'],REF['vf3'],REF['vf4']]
    add('Ray profil çeliği (iç+orta+dış, 2 ray)',b['rail'],'kg',f"={REF[b['mat']]}",'Malzeme',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Ön/arka montaj braketleri',b['brk'],'kg',f"={REF[b['mat']]}",'Malzeme',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Çelik bilyalar',b['balls'][0],'adet',b['balls'][1],'Satın alma',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Bilya kafesi (retainer)',b['ret'][0],'adet',b['ret'][1],'Satın alma',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Kilit / emniyet mekanizması',b['lock'][0],'adet',b['lock'][1],'Satın alma',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Hizalama/sıvı hat uyum elemanı',b['align'][0],'adet',b['align'][1],'Satın alma',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Bağlantı elemanları (vida, pim, yay)',1,'set',b['fast'],'Satın alma',lambda r,j:f"=$B{r}*$D{r}*{vf[j]}")
    add('Isıl işlem (yuvarlanma yolu)',b['htkg'],'kg',f"={REF['ht']}",'Proses',lambda r,j:f"=$B{r}*$D{r}")
    add('Yüzey kaplama',b['rail']+b['brk'],'kg',f"={REF[b['coat']]}",'Proses',lambda r,j:f"=$B{r}*$D{r}")
    add('Pres/şekillendirme',b['press'],'dk',f"={REF['mh']}/60",'Proses',lambda r,j:f"=$B{r}*$D{r}")
    add('CNC / delme / ikincil işlem',b['cnc'],'dk',f"={REF['mh']}/60",'Proses',lambda r,j:f"=$B{r}*$D{r}")
    a=ASM[p]
    add('Montaj işçiliği (hacme göre dk)','hacme göre','dk',f"={REF['labor']}/60",'İşçilik',lambda r,j,a=a:f"={a[j]}*$D{r}")
    add('Kalite kontrol',b['qc'],'dk',f"={REF['labor']}/60",'İşçilik',lambda r,j:f"=$B{r}*$D{r}")
    add('Rutin test (numune bazlı)',1,'set',b['test'],'Test',lambda r,j:f"=$B{r}*$D{r}")
    add('Ambalaj',1,'set',b['pack'],'Ambalaj',lambda r,j:f"=$B{r}*$D{r}")
    start=5
    for i,(name,qty,unit,price,kind,f) in enumerate(rows):
        r=start+i
        s.cell(r,1,name);s.cell(r,2,qty);s.cell(r,3,unit);c=s.cell(r,4,price);s.cell(r,9,kind)
        if not str(price).startswith('='): c.fill=IN
        if isinstance(qty,(int,float)): s.cell(r,2).fill=IN
        for j in range(4): s.cell(r,5+j,f(r,j))
    end=start+len(rows)-1
    r=end+1
    lines=[('Ara toplam (malzeme+proses+işçilik)',lambda c:f"=SUM({c}{start}:{c}{end})"),
           ('Fire/hurda',lambda c:f"={c}{r}*{REF['scrap']}"),
           ('Genel üretim gideri',lambda c:f"={c}{r}*{REF['overhead']}"),
           ('Kalıp amortismanı',lambda c:f"={REF[f'tool{p}']}/({REF['years']}*{c}$4)"),
           ('Test/doğrulama programı',lambda c:f"={REF[f'test{p}']}/{c}$4"),
           ('Garanti karşılığı (satış fiyatı × oran)',lambda c:f"={REF[f'price{p}']}*{REF['warranty']}"),
           ('Lojistik TR→AB',lambda c:f"={REF[f'log{p}']}"),
           ]
    for k,(n,fn) in enumerate(lines):
        s.cell(r+k,1,n).font=B
        for j in range(4):
            col=L(5+j); s.cell(r+k,5+j,fn(col))
    tr=r+len(lines)
    s.cell(tr,1,'TOPLAM BİRİM MALİYET (USD/set, teslim)').font=Font(bold=True,color='C00000')
    for j in range(4):
        col=L(5+j); s.cell(tr,5+j,f"=SUM({col}{r}:{col}{tr-1})").font=B
    s.cell(tr+1,1,'Hedef satış fiyatı');s.cell(tr+2,1,'Brüt kâr / set');s.cell(tr+3,1,'Brüt marj %')
    for j in range(4):
        col=L(5+j)
        s.cell(tr+1,5+j,f"={REF[f'price{p}']}")
        s.cell(tr+2,5+j,f"={col}{tr+1}-{col}{tr}")
        c=s.cell(tr+3,5+j,f"=IF({col}{tr+1}=0,0,{col}{tr+2}/{col}{tr+1})");c.number_format='0.0%'
    for rr in range(5,tr+3):
        for j in range(4): s.cell(rr,5+j).number_format='0.00'
    s.column_dimensions['A'].width=46
    for col in 'BCDEFGHI': s.column_dimensions[col].width=14
    CELLS[p]=dict(total=tr,gp=tr+2,gm=tr+3,sheet=f'BOM_P{p}')
# ---------- Summary
s=wb.create_sheet('Ozet_Birim_Maliyet',1)
s['A1']='Birim maliyet özeti (USD/set) ve aylık 10.000 USD net kâr için gereken hacim – TAHMİN';s['A1'].font=B
hdr(s,3,['Ürün','Hacim (set/yıl)','Birim maliyet','Satış fiyatı','Brüt kâr/set','Brüt marj','Yıllık brüt kâr','Yıllık sabit gider','Yıllık vergi öncesi kâr','10k USD/ay net için gereken set/ay','10k USD/ay net için gereken set/yıl'])
r=4
for p in (1,2,3):
    c=CELLS[p]
    for j in range(4):
        col=L(5+j); sh=c['sheet']
        s.cell(r,1,f'P{p}');s.cell(r,2,f"={REF[f'v{j}']}")
        s.cell(r,3,f"='{sh}'!{col}{c['total']}");s.cell(r,4,f"={REF[f'price{p}']}")
        s.cell(r,5,f"=D{r}-C{r}");s.cell(r,6,f"=IF(D{r}=0,0,E{r}/D{r})");s.cell(r,6).number_format='0.0%'
        s.cell(r,7,f"=E{r}*B{r}");s.cell(r,8,f"={REF['opex']}*12");s.cell(r,9,f"=G{r}-H{r}")
        s.cell(r,10,f'=IF(E{r}<=0,"Zarar – fiyat < maliyet",({REF["target"]}/(1-{REF["tax"]})+{REF["opex"]})/E{r})')
        s.cell(r,11,f'=IF(ISNUMBER(J{r}),J{r}*12,J{r})')
        for cc in (3,4,5,7,8,9,10,11): s.cell(r,cc).number_format='#,##0.00'
        r+=1
s.cell(r+1,1,'Not: 10k hesabı birim maliyetin seçilen hacimde gerçekleşeceğini varsayar; gereken hacim, satır hacminden çok farklıysa birim maliyet o hacimde geçerli değildir.')
for col,w in zip('ABCDEFGHIJK',[8,14,14,12,12,10,16,16,18,22,22]): s.column_dimensions[col].width=w
# ---------- Business models
s=wb.create_sheet('Is_Modelleri')
s['A1']='5 iş modeli karşılaştırması – P2 ağır GPU rayı örneği (TAHMİN, sarı hücreler düzenlenebilir)';s['A1'].font=B
hdr(s,3,['Model','Başlangıç sermayesi (USD)','İşletme sermayesi (USD)','Kalıp yatırımı (USD)','MOQ (set)','Nakit döngüsü (gün)','Alış/birim maliyet (USD/set)','Satış fiyatı (USD/set)','Brüt marj','Aylık satış (set)','Aylık brüt kâr','Aylık sabit gider','Başabaş (ay)','Ana riskler'])
M=[('1. Private label (Asya/TR üreticiden hazır ray, kendi marka)',8000,15000,0,500,90,"=Varsayimlar!$B$27*0.72",None,800,'Farklılaşma yok; Çin fiyatıyla rekabet; patent kontrolü yine gerekli'),
('2. Ortak geliştirme (TR üretici ile, kalıbı üretici öder, hacim taahhüdü)',25000,30000,0,1000,100,"=Varsayimlar!$B$27*0.62",None,1000,'Üreticiye bağımlılık; IP paylaşımı; taahhüt cezası'),
('3. Fason üretim (müşteri çizimi, üretici kalıbı)',15000,40000,20000,2000,110,"=Varsayimlar!$B$27*0.66",None,1200,'Müşteri çizimi gerekir; düşük marj'),
('4. Fason + kendi kalıbımız',60000,60000,"=Varsayimlar!$B$18",3000,120,"='BOM_P2'!F{t}",None,1500,'Kalıp yatırımı batık maliyet; müşteri onayı gecikirse nakit sıkışır'),
('5. Kendi fabrikası (pres hattı, montaj, test)',1500000,400000,"=Varsayimlar!$B$18",5000,150,"='BOM_P2'!G{t}",None,4000,'Yüksek capex; OEM onayı yıllar sürebilir; kapasite kullanımı riski')]
t2=CELLS[2]['total']
for i,m in enumerate(M,4):
    name,st,wc,tool,moq,cc,cost,_,vol,risk=m
    vals=[name,st,wc,tool,moq,cc,cost.format(t=t2) if isinstance(cost,str) else cost,f"={REF['price2']}",f"=IF(H{i}=0,0,(H{i}-G{i})/H{i})",vol,f"=(H{i}-G{i})*J{i}",f"={REF['opex']}" if i<8 else 35000,f'=IF(K{i}-L{i}<=0,"Başabaş yok",(B{i}+C{i}+N(D{i}))/(K{i}-L{i}))',risk]
    for j,v in enumerate(vals,1):
        c=s.cell(i,j,v)
        if j in (2,3,5,6,10) : c.fill=IN
    s.cell(i,9).number_format='0.0%'
    for j in (2,3,4,7,8,11,12,13): s.cell(i,j).number_format='#,##0'
s.cell(10,1,'Notlar: Model 1–3 alış maliyetleri, P2 hedef fiyatının belirli bir yüzdesi olarak varsayılmıştır (doğrulanmamış). Model 4–5 maliyetleri BOM_P2 sayfasından (10k ve 50k hacim) alınır. Model 5 aylık sabit gideri 35.000 USD varsayımıdır.')
s.column_dimensions['A'].width=58;s.column_dimensions['N'].width=60
for col in 'BCDEFGHIJKLM': s.column_dimensions[col].width=14
# ---------- Budget opportunities
s=wb.create_sheet('Butce_Firsatlari')
s['A1']='Bütçeye göre en iyi 3 fırsat (TAHMİN – teklif alınarak güncellenmeli)';s['A1'].font=B
hdr(s,3,['Bütçe (USD)','Sıra','Ürün','İş modeli','Başlangıç maliyeti (USD)','Birim maliyet (USD)','Toptan fiyat (USD)','Brüt kâr/birim','Brüt marj','İlk satış süresi','Hedef alıcı tipi','Ana risk'])
Bd=[(5000,[('Paslanmaz damlama tepsisi (drip tray)','Komisyon/aracı – TR fason sac üreticisi',4500,38,60,'2–4 ay','Sıvı soğutma entegratörleri (Asperitas, Iceotope vb.)','Numune kabulü; düşük hacim'),
           ('Rack montaj kulakları / L-ray','Aracı/trader – fason abkant',4000,4.5,9,'2–3 ay','Kabin üreticileri, entegratörler','Fiyat rekabeti'),
           ('Kablo organizer / körleme paneli','Aracı/trader',3500,3,6,'2–3 ay','DC yüklenicileri','Emtia, düşük marj')]),
(10000,[('Paslanmaz damlama tepsisi','Private label + fason',9000,35,60,'2–4 ay','Sıvı soğutma entegratörleri','Kalite/kaynak sızdırmazlığı'),
        ('CDU/manifold montaj braketleri','Fason (müşteri çizimi)',8000,12,22,'3–4 ay','CDU üreticileri, DLC entegratörleri','Çizim erişimi'),
        ('Statik L-ray + aksesuar kiti','Private label',9500,7,13,'2–4 ay','Orta ölçekli entegratörler','Rekabet')]),
(25000,[('Paslanmaz rack manifoldu prototip + drip tray seti','Fason + kendi fikstürü',24000,420,700,'4–6 ay','DLC/CDU firmaları (Avrupa)','Basınç/sızdırmazlık testi; malzeme uyumu'),
        ('CDU paslanmaz kollektör alt montajı','Fason (build-to-print)',20000,280,450,'4–6 ay','CDU üreticileri','Kaynak prosedürü sertifikası (ISO 15614/ASME IX)'),
        ('Ağır GPU rayı – private label / ortak geliştirme numune','Ortak geliştirme',25000,48,65,'6–9 ay','Entegratörler (Thomas-Krenn, 2CRSi vb.)','Patent FTO; müşteri onayı')]),
(50000,[('Manifold + drip tray + braket paketi','Fason + kendi fikstür/test standı',48000,420,700,'4–6 ay','Avrupa DLC entegratörleri','Müşteri yoğunlaşması'),
        ('Ağır GPU rayı ortak geliştirme (TR üretici kalıbı)','Ortak geliştirme',45000,48,65,'6–9 ay','Entegratörler, kabin üreticileri','FTO, test, onay'),
        ('Bakır busbar + topraklama barası','Fason (CNC/büküm/kaplama)',40000,18,30,'4–6 ay','PDU/kabin üreticileri','Kaplama kalitesi, bakır fiyatı')]),
(100000,[('Ağır GPU rayı – fason + kendi kalıbı (kısmi)','Fason + kendi kalıbı',100000,"='BOM_P2'!F%d"%t2,"=Varsayimlar!$B$27",'9–12 ay','Entegratörler, ODM ikinci kaynak','Kalıp batık maliyet; onay süresi'),
         ('Sıvı soğutma metal ürün ailesi','Fason + test standı',90000,400,650,'4–6 ay','CDU/DLC firmaları','Rekabet: Avrupa yerel fabrikatörler'),
         ('Kabin aksesuar ihracat paketi','Private label + ortak geliştirme',80000,10,18,'3–6 ay','Kabin üreticileri','Düşük marj')]),
(250000,[('Ağır GPU + sıvı soğutmalı AI rayı programı','Fason + kendi kalıbı (P2+kısmi P3)',250000,"='BOM_P2'!G%d"%t2,"=Varsayimlar!$B$27",'9–15 ay','Entegratörler, kabin üreticileri, ODM ikinci kaynak','Patent, OEM onayı, nakit döngüsü'),
         ('Manifold/CDU alt montaj hücresi (TIG/orbital kaynak + basınç testi)','Kendi küçük atölye',220000,380,650,'6–9 ay','CDU üreticileri','İşletme sermayesi, sertifikalar'),
         ('Kabin + ray entegre çözüm (TR kabin üreticisiyle)','Ortak geliştirme',200000,"='BOM_P1'!F%d"%CELLS[1]['total'],"=Varsayimlar!$B$26",'6–12 ay','Avrupa DC yüklenicileri','Kanal çatışması')])]
r=4
for bud,opts in Bd:
    for k,o in enumerate(opts,1):
        name,model,cost,uc,px,time,buyer,risk=o
        vals=[bud,k,name,model,cost,uc,px,f"=G{r}-F{r}",f"=IF(G{r}=0,0,H{r}/G{r})",time,buyer,risk]
        for j,v in enumerate(vals,1):
            c=s.cell(r,j,v)
            if j in (5,6,7) and not str(v).startswith('='): c.fill=IN
        s.cell(r,9).number_format='0.0%'
        for j in (5,6,7,8): s.cell(r,j).number_format='#,##0.00'
        r+=1
for col,w in zip('ABCDEFGHIJKL',[11,6,44,36,14,12,12,12,10,12,40,40]): s.column_dimensions[col].width=w
# ---------- Price evidence
s=wb.create_sheet('Fiyat_Kanitlari')
s['A1']='Kamuya açık fiyat kanıtları (perakende/liste fiyatı ≠ OEM sözleşme fiyatı)';s['A1'].font=B
hdr(s,3,['Ürün','Fiyat','Fiyat türü','Kaynak URL','Erişim','Güvenilirlik'])
E=[('Çin menşeli sunucu rayı (liste)','~25 USD/set','B2B liste (pazar yeri)','https://www.made-in-china.com/products-search/hot-china-products/Server_Rail.html','2026-12-06','Düşük-Orta'),
('Hunan Kaijialianyun sunucu rayı','25 USD, MOQ 10 set','B2B liste','https://www.made-in-china.com/products-search/hot-china-products/Server_Rail.html','2026-12-06','Düşük'),
('Accuride 7432 (çift)','41,13 USD','Perakende distribütör','https://www.accuride.com/','2026-12-06','Orta'),
('King Slide üretimi Dell statik ray (Newegg)','48,99 USD','Perakende','https://www.newegg.com/','2026-12-06','Orta'),
('Chenbro 84H341300-002 (King Slide üretimi kit)','~50–66 USD','Perakende','https://www.chenbro.com/','2026-12-06','Orta'),
('Dell ReadyRails II (ikinci el)','80–120 USD','Rakip pazarlama/ikinci el','https://www.metrixslide.com/','2026-12-06','Düşük'),
('King Slide OEM fiyatı','Doğrulanamadı','—','—','2026-12-06','—')]
for i,e in enumerate(E,4):
    for j,v in enumerate(e,1): s.cell(i,j,v)
for col,w in zip('ABCDEF',[44,20,24,70,12,12]): s.column_dimensions[col].width=w
wb.save(OUT);print('ok',CELLS)
