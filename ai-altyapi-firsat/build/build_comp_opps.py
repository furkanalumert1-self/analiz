import csv
OUT='/home/user/analiz/ai-altyapi-firsat'
# Asia proxy share (USA, DEU) 2025 from UN Comtrade (data/COMTRADE_ASIA_SHARE_2024_2025.csv)
A={'830242':(70.3,22.5),'830250':(82.0,68.8),'847330':(94.8,82.8),'940310':(38.4,34.4),'732690':(48.3,23.2),
   '761699':(49.3,24.0),'848180':(44.6,22.3),'841950':(36.6,12.9),'740710':(30.9,12.7),'730729':(59.2,22.6),'741220':(62.6,17.8)}
def asc(h):
    if h not in A: return None
    a=sum(A[h])/2
    return 15 if a>=60 else 12 if a>=45 else 9 if a>=30 else 6 if a>=15 else 3
# name, category, hs_proxy, hs_note, mfg(20), ai(15), capex(15), gm(10), comp(10), first(10), pat(5), tr_capability, rationale, reliability
C=[
("Ağır GPU sunucu rayı (≥70 kg, takımsız)","Ray/montaj","830242","8302.42 veya 8473.30 – bağlayıcı tarife kararı gerekli",11,15,5,8,3,4,1,"Metray, İZRAY, Array, İzmir Kalıp","King Slide %86 brüt marj (TWSE 9A2026) talebi kanıtlar; ancak 3.000+ patent ve OEM onay döngüsü giriş bariyeri","Orta"),
("Standart bilyalı sunucu rayı (1U/2U)","Ray/montaj","830242","8302.42 / 8473.30",15,8,7,3,2,4,2,"İZRAY, Array, Samet, ASK Rolly","Çin liste fiyatı ~25 USD/set (made-in-china) → TR maliyet tahmini ile rekabet zor","Orta"),
("Sıvı soğutmalı AI raf rayı (yüksek kapasite)","Ray/montaj","830242","8302.42 / 8473.30",9,15,3,8,6,3,1,"Metray + İzmir Kalıp + kaplama","NVL72 sınıfı raf; yalnız 2 TW tedarikçi öne çıkıyor (King Slide, Nan Juen); onay riski yüksek","Düşük-Orta"),
("Statik L-ray / raf braketi (L-bracket shelf rail)","Ray/montaj","830242","8302.42",18,8,12,5,4,8,4,"Tüm sac işleyiciler","Basit abkant parça; entegratör ve kabin üreticileri kolay ilk müşteri","Orta"),
("Kablo yönetim kolu (CMA)","Ray/montaj","830242","8302.42 / 8473.30",13,9,8,5,4,5,1,"İZRAY, Array (mekanizma)","King Slide CMA konulu 146 patent sonucu (Google Patents) → FTO kritik","Orta"),
("Rack montaj kulakları / 19'' adaptör braketleri","Ray/montaj","830242","8302.42.30 (CBP N303516 benzeri braket)",19,7,13,5,3,8,5,"Tüm sac işleyiciler","CBP N303516: çelik rack braketi 8302.42.3065","Orta"),
("Kafes somun, vida, rondela setleri (M6 rack)","Bağlantı","731815","7318 – Comtrade sorgulanmadı",14,6,12,3,2,6,5,"Fastener üreticileri","Emtia ürün; Çin hakim olduğu sektörel bilgi ama bu çalışmada sayısal doğrulanmadı","Düşük"),
("Takımsız (tool-less) montaj pimleri/klipsleri","Bağlantı","830242","8302.42",13,8,10,6,4,5,1,"Pres + yay üreticileri","King Slide 'tool-less' konulu 346 patent sonucu → patent riski yüksek","Düşük-Orta"),
("Sunucu kabini (42U–52U, 1.500 kg+)","Kabin/rack","940310","9403.10 (CBP N307172, N302029)",17,13,8,5,3,6,4,"Racksis, Formrack, Canovate, Estap","TR, Almanya 9403.10 ithalatında %15,7 pay (2025) → mevcut güçlü ihracat","Yüksek"),
("OCP ORv3 çerçeve ve 21'' raf","Kabin/rack","940310","9403.10",14,13,6,6,6,4,3,"Kabin üreticileri","OCP açık spesifikasyon; hiperskaler ODM zincirine giriş zor","Orta"),
("Sıcak/soğuk koridor kapatma panelleri ve kapıları","Kabin/rack","940310","9403.10 / 7610 – kapsam belirsiz",17,12,10,5,4,7,4,"Kabin + alüminyum profil firmaları","Veri merkezi yüklenicileri bölgesel tedarik tercih eder (gözlem)","Orta"),
("Körleme panelleri (blanking panels) – sac/plastik","Kabin/rack","732690","7326.90 / 3926.90",19,9,13,4,2,7,5,"Tüm sac + plastik enjeksiyon","Düşük teknoloji, düşük fiyat; hava akışı için zorunlu","Orta"),
("Raf altı tepsileri / sabit raf (shelf)","Kabin/rack","732690","7326.90",19,8,13,4,2,7,5,"Sac işleyiciler","Basit; kabin üreticilerinin tamamlayıcı ürünü","Orta"),
("Ağır sunucu tepsisi / sled (OCP tray)","Kabin/rack","847330","8473.30 – elektronik ağırlıklı kod, oran yanıltıcı",13,13,7,6,5,4,3,"İzmir Kalıp, Metray","ODM'ler kendi tasarımını yaptırır; build-to-print fırsatı","Düşük-Orta"),
("Sunucu şasi sac parçaları (build-to-print)","Şasi","847330","8473.30",15,13,6,5,3,4,4,"İzmir Kalıp, TKG, Coşkunöz","Asya payı %94,8 (ABD) ama kod GPU kartı vb. içerir → payı kullanma","Düşük"),
("Disk/GPU taşıyıcı (caddy/sled bracket)","Şasi","847330","8473.30",14,10,9,5,4,4,3,"Sac + plastik","Hacim yüksek, birim fiyat düşük","Düşük-Orta"),
("Sıvı soğutma rack manifoldu (paslanmaz, dikey)","Sıvı soğutma","730729","7307.29 (paslanmaz fitting) / 8481 – kesin değil",13,15,9,8,6,6,3,"Güneş Paslanmaz + CNC + TIG kaynak","Asya payı ABD 7307.29 %59,2; DLC hızla büyüyor; Avrupa CDU/DLC firmaları yerel fabrikasyon arıyor (gözlem)","Orta"),
("CDU için paslanmaz boru/kollektör alt montajları","Sıvı soğutma","730729","7307.29 / 7306",15,14,10,7,6,7,4,"Paslanmaz fabrikasyon firmaları","Vertiv/CoolIT benzeri CDU üreticileri alt montaj satın alır; TR paslanmaz kaynak kabiliyeti yaygın","Orta"),
("Damlama / sızıntı tepsisi (drip tray, paslanmaz)","Sıvı soğutma","732690","7326.90 / 7323",19,12,13,6,6,8,5,"Tüm paslanmaz sac işleyiciler","Düşük sermaye, patent riski düşük; DLC raflarında sızıntı koruması","Orta"),
("Hızlı bağlantı (UQD/QD) kaplinleri","Sıvı soğutma","848180","8481.80 / 7307",8,15,4,9,5,3,1,"Hassas CNC + conta","Fositek gibi TW firmaları UQD'ye giriyor; sızdırmazlık sertifikası ve patent yoğun","Orta"),
("Bakır soğuk plaka (cold plate) gövdesi","Sıvı soğutma","741999","7419 / 8419.50 – Comtrade 741999 sorgulanmadı",8,15,4,8,5,3,2,"CNC + vakum lehim (TR'de sınırlı)","Mikro kanal işleme + vakum lehim yüksek capex","Düşük"),
("Bakır bara (busbar) – raf güç dağıtımı","Güç","740710","7407.10 (rafine bakır çubuk/profil)",15,13,10,6,6,6,4,"Sarkuysan + CNC/büküm + kaplama","ORv3 48V busbar; ABD Asya payı %30,9 → orta bağımlılık","Orta"),
("Busbar bağlantı klipsleri / power clip","Güç","741220","7412.20 (bakır alaşım fitting)",11,14,7,8,6,4,2,"Hassas pres + gümüş kaplama","ABD 7412.20 Asya payı %62,6; kaplama ve temas direnci testi gerekir","Orta"),
("PDU gövdesi ve montaj braketi (sac)","Güç","732690","7326.90 (yalnız mekanik kısım)",18,11,12,5,4,7,4,"Sac + boya","PDU üreticileri gövde için build-to-print yaptırır","Orta"),
("Topraklama barası ve topraklama kitleri","Güç","741999","7419 / 8536 – doğrulanmadı",17,9,13,5,4,7,5,"Oray Metal, bakır işleyiciler","Düşük teknoloji; veri merkezi kurulum sarf malzemesi","Düşük-Orta"),
("Kablo tavası / kablo merdiveni (DC tipi)","Kablo","732690","7326.90 / 7308.90",18,11,10,4,3,8,5,"Ardıç, Novi Metal, Oray, Can Kanal","TR güçlü ihracatçı; düşük marj, yoğun rekabet","Orta"),
("Rack üstü tel kablo kanalı (wire basket)","Kablo","732690","7326.20 / 7326.90",17,10,11,4,3,8,5,"Kablo tava üreticileri","Avrupa DC yüklenicilerine doğrudan satış mümkün","Orta"),
("Dikey/yatay kablo organizer (raf içi)","Kablo","732690","7326.90",19,9,13,5,3,8,5,"Sac işleyiciler","Basit; kabin aksesuarı","Orta"),
("Fiber kanal sistemi (plastik)","Kablo","392690","3926.90 – sorgulanmadı",14,10,9,5,4,6,4,"Plastik ekstrüzyon","Panduit/Corning ağırlıklı; giriş zor","Düşük"),
("Alüminyum heatsink profili (ekstrüzyon)","Termal","761699","7616.99 / 8473.30",15,12,10,5,4,5,4,"Mekaline, Asaş, Çuhadaroğlu","Ekstrüzyon kapasitesi TR'de güçlü; GPU heatsink'leri ise vapor chamber ağırlıklı","Orta"),
("Fan duvarı / fan tray sac gövdesi","Termal","847330","8473.30 / 8414.59",16,11,11,5,4,6,4,"Sac işleyiciler","Fanlar Asya'dan, gövde yerel üretilebilir","Düşük-Orta"),
("Arka kapı ısı eşanjörü (RDHx) çerçevesi","Termal","841950","8419.50",12,14,6,7,6,5,3,"Isı eşanjörü + sac","NLD 8419.50 ithalatında TR payı %25,3 (2025) → TR ısı eşanjörü ihracatında güçlü","Orta"),
("Isı eşanjörü (plakalı/lehimli) – CDU için","Termal","841950","8419.50",11,14,4,7,5,4,3,"TR ısı eşanjörü üreticileri (araştırılmadı)","ABD Asya payı %36,6; Avrupa'da TR rekabetçi (NLD verisi)","Orta"),
("Daldırma soğutma tankı (immersion tank)","Sıvı soğutma","732690","7309 / 8419 – doğrulanmadı",14,12,8,7,7,5,3,"Paslanmaz tank üreticileri","Asperitas, Submer gibi firmalar küçük hacimli fabrikasyon alır","Düşük-Orta"),
("Paslanmaz/EPDM esnek hortum montajları","Sıvı soğutma","400942","4009 / 8307 – sorgulanmadı",12,14,9,6,5,5,3,"Hortum montajcıları","Sızdırmazlık testi ve malzeme uyumluluğu (PG25) gerekir","Düşük"),
("Bağlantı braketleri – CDU ve manifold montajı","Sıvı soğutma","732690","7326.90",19,12,13,5,5,7,5,"Sac işleyiciler","Basit ama DLC ile birlikte büyüyen kalem","Orta"),
("Rack tekerleği ve dengeleme ayakları","Kabin/rack","830220","8302.20 – sorgulanmadı",13,9,10,5,4,6,4,"Emes Teker (TR)","Ağır yük (1.500 kg+) teker gerekli","Düşük"),
("Deprem izolasyon platformu / rack tabanı","Kabin/rack","730890","7308.90 – sorgulanmadı",13,10,8,6,7,5,3,"Çelik konstrüksiyon","Deprem bölgesi tecrübesi TR için avantaj olabilir; sertifikasyon gerekli","Düşük"),
("Yükseltilmiş döşeme destek ayakları (pedestal)","Bina","730890","7308.90 – sorgulanmadı",15,8,9,4,3,6,4,"Çelik/alüminyum döşeme","Kingspan/Tate ağırlıklı pazar","Düşük"),
("Yükseltilmiş döşeme paneli (perfore)","Bina","730890","7308.90 / 9406",13,9,7,4,3,5,4,"Panel üreticileri","Hava akışı perfore paneller AI yoğunluğuyla önemini koruyor","Düşük"),
("Kablo geçiş fırçaları / grommet","Kabin/rack","392690","3926.90 – sorgulanmadı",17,8,13,6,4,7,5,"Plastik enjeksiyon","Küçük, düşük değerli","Düşük"),
("Rack kilitleri ve kol (handle) setleri","Kabin/rack","830140","8301.40 – sorgulanmadı",13,8,9,5,3,5,4,"Kilit üreticileri","Southco/Emka hakim; giriş zor","Düşük"),
("Menteşe (kabin kapısı)","Kabin/rack","830210","8302.10 – sorgulanmadı",17,7,11,4,3,6,4,"İZRAY (menteşe üretiyor), Samet","Mobilya menteşe hattı uyarlanabilir","Düşük-Orta"),
("Sunucu ön çerçevesi (bezel) – metal","Şasi","847330","8473.30",15,8,10,5,4,5,4,"Sac + boya","Özelleştirme talebi yüksek, hacim düşük","Düşük"),
("EMI conta / parmak yay (beryllium copper)","Şasi","741999","7419 – sorgulanmadı",9,10,8,7,5,4,3,"Hassas pres","Malzeme ve kaplama sertifikasyonu gerekli","Düşük"),
("Sızıntı dedektör sensör kablosu tutucuları","Sıvı soğutma","732690","7326.90",17,10,13,5,5,6,5,"Sac/plastik","Küçük aksesuar, tek başına iş modeli zayıf","Düşük"),
("GPU destek braketi (anti-sag)","Şasi","847330","8473.30",16,10,11,5,4,5,3,"Sac işleyiciler","Ağır GPU kartlarının sarkmasını önler; ODM tasarımı","Düşük"),
("Rack yük dengeleme çapraz kirişleri","Kabin/rack","940310","9403.10 / 7308.90",17,11,11,4,4,6,4,"Kabin üreticileri","1.500 kg+ AI raflarında statik yük artışı","Orta"),
("Konteyner/modüler DC iskelet çelik konstrüksiyonu","Bina","730890","7308.90 – sorgulanmadı",14,11,5,5,4,5,4,"Çelik yapı firmaları","Proje bazlı; büyük sermaye","Düşük"),
("Busway (bara kanalı) mekanik gövdesi","Güç","853690","8536.90 / 7610 – sorgulanmadı",11,12,6,6,4,4,3,"Pano üreticileri","Elektrik sertifikası (IEC 61439-6) zorunlu","Düşük"),
("Elektrik panosu / RPP sac gövde","Güç","853710","8537.10 (tamamı elektriksel) – kapsam dışı riski",15,11,9,5,3,6,4,"Mepsan, pano üreticileri","Gövde fabrikasyonu TR'de yaygın","Düşük"),
("Jeneratör/UPS akü rafı (çelik)","Güç","940310","9403.10 / 7308.90",17,9,11,4,3,6,4,"Raf üreticileri","AI DC'lerde BESS/UPS büyüyor","Düşük-Orta"),
("Paslanmaz soğutma suyu borulama prefabrik spool","Sıvı soğutma","730729","7307.29 / 7306.40",16,13,8,6,5,6,4,"Paslanmaz boru fabrikatörleri","Avrupa DC yüklenicileri prefabrikasyona yöneliyor (gözlem)","Orta"),
("Vana gövdeleri ve küresel vanalar (DN15–50)","Sıvı soğutma","848180","8481.80",11,12,6,6,3,4,3,"TR vana üreticileri (araştırılmadı)","TR 8481.80 ihracatı 609,9 M USD (2024) – kabiliyet var, pazar rekabetçi","Orta"),
("Basınç sensörü gövdesi / termowell (paslanmaz)","Sıvı soğutma","730729","7307.29 / 9026",14,11,10,6,5,5,4,"CNC firmaları","Sensör elektroniği hariç gövde","Düşük"),
("Kablo bağı montaj tabanı / velcro tutucu","Kablo","392690","3926.90",15,7,13,4,2,6,5,"Plastik","Emtia","Düşük"),
("Rack seviye ayarlı stabilizatör ayakları","Kabin/rack","830242","8302.42 / 7318",17,8,12,4,4,6,4,"Sac + cıvata","Basit, kabin üreticisi aksesuarı","Düşük"),
("Ray montaj aksesuar kiti (vida, adaptör, pim)","Ray/montaj","830242","8302.42",18,8,13,5,3,7,4,"Sac + fastener","Ray üreticileri dışarıdan alabilir; düşük değer","Düşük-Orta"),
("Sunucu taşıma/servis kaldırma arabası (server lift)","Servis ekipmanı","842710","8427 / 8428 – sorgulanmadı",14,11,9,7,6,6,4,"Metin Akın Metal (araba üretiyor)","Ağır GPU sunucu (50–80 kg) montajı için kaldırma ekipmanı gerekli; Metin Akın ilgili ürün grubu","Düşük-Orta"),
("Rack nakliye kasası / shock pallet","Lojistik","441520","4415 / 7326 – sorgulanmadı",15,11,10,5,5,6,5,"Ambalaj + sac","Rack-scale sevkiyat (NVL72 ~1,3–1,5 t) özel palet gerektirir","Düşük"),
]
H=['id','urun','kategori','hs_proxy','hs_not','asya_pay_usa_2025','asya_pay_deu_2025','tr_uretilebilirlik_20','asya_bagimliligi_15','ai_talep_15','dusuk_capex_15','brut_marj_10','dusuk_rekabet_10','ilk_musteri_kolayligi_10','dusuk_patent_sertifika_5','toplam_100','asya_skoru_kaynagi','tr_kabiliyet_ornek_firmalar','gerekce','guvenilirlik']
rows=[]
for i,c in enumerate(C,1):
    n,cat,h,hn,m,ai,cx,gm,cp,fc,pt,tr,why,rel=c
    s=asc(h)
    if h=='847330':
        s=9; au,ad=A[h]; src='HS847330 Asya payı (ABD %94,8) GPU kartı/anakart içerdiği için kullanılmadı → temkinli 9/15 (DÜŞÜK GÜVENİLİRLİK)'
    elif s is None:
        s=8; src='Comtrade sorgulanmadı → nötr 8/15 varsayıldı (DÜŞÜK GÜVENİLİRLİK)'; au=ad='N/A'
    else:
        au,ad=A[h]; src=f'UN Comtrade HS{h} 2025 ABD %{au} / DEU %{ad} ortalaması (proxy, ürünü tam temsil etmez)'
    tot=m+s+ai+cx+gm+cp+fc+pt
    rows.append([i,n,cat,h,hn,au,ad,m,s,ai,cx,gm,cp,fc,pt,tot,src,tr,why,rel])
rows.sort(key=lambda r:-r[15])
for k,r in enumerate(rows,1): r[0]=k
with open(f'{OUT}/AI_COMPONENT_OPPORTUNITIES.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(H);w.writerows(rows)
for r in rows[:15]: print(r[0],r[15],r[1])
print(len(rows))
