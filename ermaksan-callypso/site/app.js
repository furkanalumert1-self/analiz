(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var esc=function(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]})};
var nf=new Intl.NumberFormat("tr-TR",{maximumFractionDigits:0}), nf1=new Intl.NumberFormat("tr-TR",{maximumFractionDigits:1});
var LEADS=window.ERM_LEADS||[], ST=window.ERM_STATS||{};

/* nav */
var tg=$(".navtoggle"), nav=$("#nav");
tg.addEventListener("click",function(){var o=nav.classList.toggle("open");tg.setAttribute("aria-expanded",o)});
$$("#nav a").forEach(function(a){a.addEventListener("click",function(){nav.classList.remove("open");tg.setAttribute("aria-expanded","false")})});
if("IntersectionObserver" in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){$$("#nav a").forEach(function(a){a.classList.toggle("on",a.getAttribute("href")==="#"+e.target.id)})}})},{rootMargin:"-45% 0px -50% 0px"});
  $$("main section[id]").forEach(function(s){io.observe(s)});
}

/* stats */
$$("[data-stat]").forEach(function(el){var k=el.getAttribute("data-stat");if(ST[k]!=null)el.textContent=ST[k]});

/* countries */
var C=[["Polonya",2263,97.8,88],["Almanya",6305,204.8,87],["Fransa",2337,136.8,78],["İtalya",2098,54.5,77],["Birleşik Krallık",2416,59.5,72],
["Romanya",561,17.1,69],["Çekya",1023,12.0,67],["ABD",11301,92.8,66],["Hollanda",949,10.9,65],["Kanada",3434,6.7,61],["Suudi Arabistan",426,2.9,56],["BAE (2023)",563,8.3,52]];
$("#countryTbl tbody").innerHTML=C.map(function(c,i){return "<tr"+(i<2||c[0]==="İtalya"?" class=\"hl\"":"")+"><td>"+(i<2||c[0]==="İtalya"?"<b>"+c[0]+"</b>":c[0])+"</td><td class=\"num\">"+nf.format(c[1])+"</td><td class=\"num\">"+nf1.format(c[2])+"</td><td class=\"num\">%"+nf1.format(c[2]/c[1]*100)+"</td><td class=\"num\">"+c[3]+"</td></tr>"}).join("");

/* leads */
function uniq(a){return a.filter(function(x,i){return a.indexOf(x)===i}).sort(function(x,y){return x.localeCompare(y,"tr")})}
function fill(sel,vals){var s=$(sel);vals.forEach(function(v){var o=document.createElement("option");o.textContent=v;o.value=v;s.appendChild(o)})}
fill("#fUlke",uniq(LEADS.map(function(l){return l.ulke})));
fill("#fTip",uniq(LEADS.map(function(l){return l.sirket_tipi})));
fill("#fSek",uniq(LEADS.map(function(l){return l.sektor})));
var COL={urun:"#11793a",faaliyet:"#1BA64F",sinyal:"#b45309",erisim:"#2453a6",pazar:"#667085",veri:"#9aa4b2"};
var LBL={urun:"Ürün",faaliyet:"Faaliyet",sinyal:"Sinyal",erisim:"Erişim",pazar:"Pazar",veri:"Veri"};
function card(l){
  var b=l.puan_bilesenleri, bar=Object.keys(COL).map(function(k){return "<i style=\"width:"+b[k]+"%;background:"+COL[k]+"\" title=\""+LBL[k]+": "+b[k]+"\"></i>"}).join("");
  var sig=l.sinyal?"<div class=\"sig\"><b>Sinyal"+(l.sinyal_tarihi?" · "+esc(l.sinyal_tarihi):"")+":</b> "+esc(l.sinyal)+(l.sinyal_kaynagi?" <a href=\""+esc(l.sinyal_kaynagi)+"\" target=\"_blank\" rel=\"noopener\">kaynak</a>":"")+"</div>":"<div class=\"sig none\">Kamuya açık yatırım/genişleme sinyali bulunamadı — ürün uyumu nedeniyle listede.</div>";
  var dm=esc(l.hedef_karar_verici)+(l.karar_verici_adi?"<br><span class=\"small\">Künyede yayımlanan yönetici: "+esc(l.karar_verici_adi)+" (<a href=\""+esc(l.karar_verici_kaynagi)+"\" target=\"_blank\" rel=\"noopener\">kaynak</a>)</span>":"");
  return "<article class=\"lead-card\"><div class=\"lc-top\"><div><h3>"+esc(l.sirket)+"</h3><div class=\"lc-meta\">"+esc(l.ulke)+" · "+esc(l.sehir)+" · "+esc(l.sektor)+" · "+esc(l.sirket_tipi.split("—")[1]||l.sirket_tipi)+"</div></div><div class=\"score "+esc(l.sinif)+"\">"+l.puan+"<small>"+esc(l.sinif)+" sınıfı</small></div></div>"
   +"<div class=\"bar\" aria-hidden=\"true\">"+bar+"</div>"
   +"<div class=\"lc-row\"><b>Eşleşen Ermaksan ürünü:</b> "+esc(l.eslesen_ermaksan_urunu)+"</div>"
   +"<div class=\"lc-row\"><b>Neden:</b> "+esc(l.neden_potansiyel)+"</div>"+sig
   +"<div class=\"lc-row\"><b>Hedef karar verici:</b> "+dm+"</div>"
   +"<div class=\"lc-links\"><a href=\""+esc(l.web)+"\" target=\"_blank\" rel=\"noopener\">Web sitesi ↗</a>"+(l.kaynaklar||[]).filter(function(k){return k!==l.web}).slice(0,2).map(function(k,i){return "<a href=\""+esc(k)+"\" target=\"_blank\" rel=\"noopener\">Kaynak "+(i+1)+" ↗</a>"}).join("")+"</div></article>";
}
function renderLeads(){
  var u=$("#fUlke").value,g=$("#fGrup").value,t=$("#fTip").value,s=$("#fSek").value,p=+$("#fPuan").value,all=$("#fAll").checked;
  $("#fPuanOut").textContent=p;
  var list=LEADS.filter(function(l){return (!u||l.ulke===u)&&(!g||l.urun_grubu.indexOf(g)>-1)&&(!t||l.sirket_tipi===t)&&(!s||l.sektor===s)&&l.puan>=p});
  var shown=all?list:list.slice(0,10);
  $("#leadCount").textContent=(all?"Doğrulanmış uygun firmalar: ":"En güçlü ")+shown.length+" firma gösteriliyor"+(all?"":" (filtreye uyan toplam "+list.length+"; tümünü görmek için kutuyu işaretleyin)")+".";
  $("#leadList").innerHTML=shown.length?shown.map(card).join(""):"<p class=\"muted\">Bu filtrelerle eşleşen firma yok.</p>";
}
["#fUlke","#fGrup","#fTip","#fSek","#fPuan","#fAll"].forEach(function(id){$(id).addEventListener("input",renderLeads)});
renderLeads();


/* A/B/C sequence — Peecon example */
var SEQ=[
 {t:"1. e-posta · gün 0", v:{
  A:{a:"Açı A — Sinyal: fabrika genişlemesi",s:"Your Patagonweg expansion – gearbox capacity for 2027",b:"Dear [Name],\n\nI read that the new production hall at Patagonweg should be ready in spring 2027 – congratulations.\n\nI work with Ermaksan Makina Dişli, a gear and gearbox manufacturer in Ankara. Among others, they build feed-mixer gearboxes (302 to 1002 series, angular and planetary) and grind their gears in-house.\n\nWhen output grows, gearbox lead times often become the bottleneck. Would it be useful to compare one of your current feed-mixer gearboxes with an Ermaksan equivalent before your 2027 supplier planning?\n\nKind regards,\n[Name] – on behalf of Ermaksan Makina Dişli"},
  B:{a:"Açı B — Ürün: 3 helezonlu Biga Topliner",s:"Feed-mixer gearboxes for the Biga Topliner (3 augers)",b:"Dear [Name],\n\nWith three augers per machine, the Biga Topliner Mammoet needs three gearboxes where most mixers need one or two.\n\nErmaksan Makina Dişli manufactures angular and planetary feed-mixer gearboxes (302, 502, 702 and 1002 types) and can match existing interfaces from a drawing or a nameplate.\n\nWould your engineering team be open to receiving a short comparison sheet for the gearbox you use on the Topliner?\n\nKind regards,\n[Name] – on behalf of Ermaksan Makina Dişli"},
  C:{a:"Açı C — Tedarik güvenliği: ikinci kaynak",s:"A second source for feed-mixer gearboxes",b:"Dear [Name],\n\nMany European feed-mixer manufacturers rely on one or two gearbox suppliers. Ermaksan Makina Dişli, a Turkish gear and gearbox maker, supplies feed-mixer, manure-spreader and bale-processor gearboxes and can work to customer drawings.\n\nWe usually start small: one gearbox type, a technical comparison, and a sample only if your engineers are satisfied.\n\nIs a second source something Peecon is looking at for 2027?\n\nKind regards,\n[Name] – on behalf of Ermaksan Makina Dişli"}}},
 {t:"2. e-posta · gün 4", v:{
  A:{a:"Açı A — Somut öneri",s:"RE: Your Patagonweg expansion",b:"Dear [Name],\n\nA short follow-up: if you send us the nameplate photo of one gearbox you use today, Ermaksan's engineers will prepare a one-page comparison (ratio, torque, interface, lead time). No commitment needed.\n\nKind regards,\n[Name]"},
  B:{a:"Açı B — Teknik veri",s:"RE: Feed-mixer gearboxes for the Biga Topliner",b:"Dear [Name],\n\nI've attached the data sheet for Ermaksan's 702 and 1002 type feed-mixer gearboxes. Ermaksan's engineers would be happy to check the fit against your current unit.\n\nKind regards,\n[Name]"},
  C:{a:"Açı C — Referans ve tesis",s:"RE: A second source for feed-mixer gearboxes",b:"Dear [Name],\n\nSome background on Ermaksan: an in-house gear plant in Ankara with CNC profile grinding, and gears, gearboxes and couplings built under one roof, including heavy-duty special gearboxes such as a ship-lifting unit with 322,500 Nm output torque. A 15-minute call with your purchasing team would be enough to see if it is worth a closer look.\n\nKind regards,\n[Name]"}}},
 {t:"3. e-posta · gün 10", v:{
  A:{a:"Açı A — Nazik kapanış",s:"RE: Your Patagonweg expansion",b:"Dear [Name],\n\nI won't keep writing. If gearbox capacity becomes a topic while the new hall is ramping up, just reply to this email and we will send a comparison within a week.\n\nKind regards,\n[Name]"},
  B:{a:"Açı B — Doğru kişi",s:"RE: Biga Topliner gearboxes",b:"Dear [Name],\n\nIf gearbox sourcing sits with someone else in your engineering or purchasing team, could you point me to the right person? I'll keep it short.\n\nKind regards,\n[Name]"},
  C:{a:"Açı C — Zamanlama",s:"RE: Second source for 2027",b:"Dear [Name],\n\nIf now isn't the right time, when would supplier planning for 2027 be a better moment to get back to you? I'll make a note and follow up then.\n\nKind regards,\n[Name]"}}}
];
var sq=0, sv="A";
function renderSeq(){
  var st=document.getElementById("seqSteps"); if(!st) return;
  st.innerHTML=SEQ.map(function(x,i){return "<button role=\"tab\" class=\""+(i===sq?"on":"")+"\" data-i=\""+i+"\">"+esc(x.t)+"</button>"}).join("");
  $("#seqVars").innerHTML=["A","B","C"].map(function(k){return "<button role=\"tab\" class=\""+(k===sv?"on":"")+"\" data-v=\""+k+"\">Seçenek "+k+"</button>"}).join("");
  var m=SEQ[sq].v[sv];
  $("#seqMail").innerHTML="<p class=\"angle\">"+esc(m.a)+"</p><p class=\"mhead\"><b>Subject:</b> "+esc(m.s)+"</p><pre>"+esc(m.b)+"</pre>";
  $("#seqNote").textContent="Gönderim zamanı: "+SEQ[sq].t+". Yanıt gelirse dizi durur; olumsuz yanıt veya çıkış talebinde firma listeden çıkarılır.";
}
document.addEventListener("click",function(e){var b=e.target.closest("#seqSteps button");if(b){sq=+b.getAttribute("data-i");renderSeq()}var c=e.target.closest("#seqVars button");if(c){sv=c.getAttribute("data-v");renderSeq()}});
renderSeq();

/* RFQ demo */
var STEPS=["Gelen talep","Çıkarılan teknik bilgiler","Eksik bilgiler","Müşteri cevap taslağı","Teknik ekip onayı","Teklif ve takip durumu"];
var R={
 gear:{
  mail:"From: purchasing@[örnek-müşteri].example\nSubject: RFQ – Custom Helical Gear Manufacturing\n\nHello,\n\nWe are looking for a supplier for custom helical gears used in our industrial machinery.\n\nInitial requirements:\n- Gear type: Helical gear\n- Module: 5 mm\n- Number of teeth: 42\n- Material: 18CrNiMo7-6\n- Quantity: 100 units\n- Application: Industrial transmission system\n- Requested delivery: 8 weeks\n- Technical drawing: To be provided\n\nCould you please confirm your manufacturing capability, estimated lead time and quotation requirements?\n\nBest regards.",
  meta:"RFQ-2026-014 · Alındı: 18.11.2026 09:42 · Dil: İngilizce · Ek: yok",
  ext:[["Ürün tipi","Helis dişli","ok"],["Modül","5 mm","warn","normal / alın belirtilmemiş"],["Diş sayısı","42","ok"],["Malzeme","18CrNiMo7-6 (EN 10084)","ok"],["Miktar","100 adet","ok"],["Kullanım alanı","Endüstriyel güç aktarım sistemi","warn","tork/devir yok"],["İstenen teslim","8 hafta","warn","başlangıç noktası belirsiz"],["Teknik çizim","Yok — sonra gönderilecek","miss"]],
  miss:[["k","Teknik çizim ve revizyon no","Tüm ölçü ve toleransların tek kaynağı"],["k","Normal mi alın modülü mü?","Helis dişlide çap hesabını değiştirir"],["k","Helis açısı ve yönü","Kesici ve kurulum seçimi"],["k","Basınç açısı","Takım seçimi"],["k","Diş genişliği","Malzeme ve işleme süresi"],["y","Tolerans / kalite sınıfı (ISO 1328, DIN 3962)","Taşlama ihtiyacı"],["y","Isıl işlem ve sertleştirme derinliği","Süreç planı"],["y","Yüzey ve çekirdek sertliği","Kalite kontrol kriteri"],["o","Yüzey kalitesi (Ra)","Taşlama/honlama"],["o","Test ve sertifika (EN 10204 3.1)","Dokümantasyon"],["o","Teslimat koşulları (Incoterms)","Lojistik"]],
  reply:"Subject: RE: RFQ – Custom Helical Gear Manufacturing\n\nDear [Name],\n\nThank you for your enquiry regarding 100 custom helical gears (m5, z=42, 18CrNiMo7-6).\n\nTo allow our engineering team to review manufacturability and prepare an accurate quotation, could you please share:\n\n1. The technical drawing with revision number\n2. Whether 5 mm is the normal or transverse module\n3. Helix angle and hand, pressure angle and face width\n4. Required accuracy grade (ISO 1328 or DIN 3962)\n5. Heat treatment, case depth and surface/core hardness\n6. Required inspection documents or certificates (e.g. EN 10204 3.1)\n7. Delivery terms (Incoterms) and destination\n\nOnce we receive these details, our engineering team will review the request and we will come back to you with lead time and quotation.\n\nKind regards,\n[Sales representative]\nErmaksan Makina Dişli",
  review:[["Satış temsilcisi","Cevap taslağını kontrol eder ve gönderir","Termin veya fiyat yazmaz"],["Mühendis","Çizim gelince üretilebilirlik, taşlama planı, ısıl işlem","Yapay zekâ bu alanları doldurmaz"],["Satış müdürü","Fiyat, ödeme, teslim şartları","Onay olmadan teklif çıkmaz"]],
  timeline:[["18.11 09:42","RFQ alındı, otomatik analiz"],["18.11 10:05","Eksik bilgi e-postası satış onayıyla gönderildi (simülasyon)"],["21.11","Müşteri çizim Rev.B gönderdi → mühendise atandı"],["25.11","Mühendis değerlendirmesi tamam → fiyatlandırma"],["27.11","Satış müdürü onayı → Teklif TKL-2026-131 gönderildi"],["02.12","5. gün takip hatırlatması (taslak onaya düşer)"]]
 },
 twin:{
  mail:"From: maintenance@[örnek-hazır-beton].example\nSubject: Enquiry – Replacement gearbox for twin-shaft concrete mixer\n\nHello,\n\nWe operate a 3 m³ twin-shaft concrete mixer at one of our batching plants and are looking for a replacement gearbox / an alternative supplier.\n\n- Mixer: twin shaft, 3 m³ compacted concrete output\n- Motor: 2 × 55 kW, 1480 rpm\n- Existing gearbox: [brand/model on nameplate]\n- Quantity: 2 units (1 + 1 spare)\n- Delivery: Poland, as soon as possible\n\nCan you offer a compatible gearbox? Please send price and lead time.\n\nRegards,",
  meta:"RFQ-2026-015 · Alındı: 19.11.2026 14:10 · Dil: İngilizce · Ek: yok",
  ext:[["Ürün tipi","Twinshaft mikser redüktörü","ok"],["Uygulama","Beton santrali, çift milli mikser","ok"],["Mikser hacmi","3 m³","ok"],["Motor","2 × 55 kW, 1480 d/d","ok"],["Miktar","2 adet (1 + 1 yedek)","ok"],["Teslim yeri","Polonya","ok"],["Mevcut redüktör","Belirtilmemiş","miss"],["Termin","\"En kısa sürede\"","warn","tarih yok"]],
  miss:[["k","Mevcut redüktör marka/model + etiket fotoğrafı","Muadil tanımı için"],["k","Çıkış devri ve çıkış torku","Oran ve boyut"],["k","Çıkış mili ölçüleri, bağlantı flanşı","Montaj uyumu"],["k","İki redüktör arası senkronizasyon tipi","Çift milli mikserde kritik"],["y","Montaj pozisyonu","Yağlama"],["y","Günlük çalışma süresi, ortam sıcaklığı","Servis faktörü"],["o","Soğutma/yağlama sistemi","Ek donanım"],["o","Incoterms","Lojistik"]],
  reply:"Subject: RE: Replacement gearbox for twin-shaft concrete mixer\n\nDear [Name],\n\nThank you for your enquiry for two gearboxes for your 3 m³ twin-shaft mixer (2 × 55 kW, 1480 rpm).\n\nSo that our engineers can check which Ermaksan unit could be suitable, could you please send:\n\n1. A photo of the nameplate of the existing gearbox (brand, model, ratio)\n2. Output speed and output torque, if known\n3. Output shaft dimensions and flange / mounting drawing\n4. How the two shafts are synchronised\n5. Operating hours per day and ambient temperature\n6. Preferred delivery terms (Incoterms)\n\nWe will come back to you after our engineering review.\n\nKind regards,\n[Sales representative]\nErmaksan Makina Dişli",
  review:[["Satış temsilcisi","Cevap taslağını onaylar","\"Uyumlu\" ifadesini kullanmaz"],["Mühendis","Muadil ürün kararını verir (tork, oran, arayüz)","Muadil önerisi yalnızca mühendis kararıyla"],["Satış müdürü","Fiyat ve termin","Onaysız teklif yok"]],
  timeline:[["19.11 14:10","RFQ alındı, otomatik analiz"],["19.11 15:00","Etiket fotoğrafı ve ölçü talebi gönderildi (simülasyon)"],["22.11","Müşteri etiket fotoğrafı gönderdi → mühendis"],["26.11","Mühendis: muadil ürün mümkün, flanş adaptörü gerekli"],["28.11","Teklif TKL-2026-133 satış onayıyla gönderildi"],["03.12","5. gün takip hatırlatması"]]
 }
};
var cur="gear", step=0;
function stTag(s,n){return s==="ok"?"<span class=\"st ok\">Net</span>":s==="warn"?"<span class=\"st warn\">Doğrulanmalı"+(n?" — "+esc(n):"")+"</span>":"<span class=\"st miss\">Eksik</span>"}
function renderRfq(){
  var d=R[cur];
  $("#rfqSteps").innerHTML=STEPS.map(function(s,i){return "<li class=\""+(i===step?"on":i<step?"done":"")+"\" data-i=\""+i+"\" tabindex=\"0\">"+s+"</li>"}).join("");
  var h="";
  if(step===0){h="<p class=\"small muted\">"+esc(d.meta)+"</p><div class=\"rfq-mail\">"+esc(d.mail)+"</div>"}
  else if(step===1){h="<div class=\"rfq-split\"><div class=\"rfq-mail\">"+esc(d.mail)+"</div><div><h3>Çıkarılan teknik bilgiler</h3><table class=\"kv\">"+d.ext.map(function(e){return "<tr><td>"+esc(e[0])+"</td><td><b>"+esc(e[1])+"</b>"+stTag(e[2],e[3])+"</td></tr>"}).join("")+"</table><p class=\"small muted\">Her değerin yanında e-postadaki kaynak ifade saklanır; mühendis tek tıkla doğrulayabilir.</p></div></div>"}
  else if(step===2){var k=d.miss.filter(function(m){return m[0]==="k"}).length;h="<h3>Teklif öncesi tamamlanması gereken "+d.miss.length+" bilgi <span class=\"st miss\">"+k+" kritik</span></h3><ul class=\"miss-list\">"+d.miss.map(function(m){return "<li><span class=\"pri "+m[0]+"\">"+({k:"Kritik",y:"Yüksek",o:"Orta"})[m[0]]+"</span><b>"+esc(m[1])+"</b><span class=\"small muted\">"+esc(m[2])+"</span></li>"}).join("")+"</ul><p class=\"small muted\">Liste, ürün tipine göre Ermaksan mühendisleriyle birlikte hazırlanan kural setinden gelir; yapay zekâ \"eksik\" kararını tahmine göre vermez.</p>"}
  else if(step===3){h="<span class=\"draft\">TASLAK — satış temsilcisi onayı bekliyor</span><div class=\"rfq-mail\">"+esc(d.reply)+"</div><p class=\"small muted\">Taslak fiyat, termin veya teknik uygunluk taahhüdü içermez.</p>"}
  else if(step===4){h="<h3>Onay zinciri</h3><div class=\"approve\">"+d.review.map(function(r){return "<div><p class=\"who\">"+esc(r[0])+"</p><p>"+esc(r[1])+"</p><p class=\"lock\">🔒 "+esc(r[2])+"</p></div>"}).join("")+"</div><p class=\"small muted mt\">Yapay zekânın dolduramadığı alanlar: üretilebilirlik · teknik uygunluk · malzeme alternatifi · maliyet · satış fiyatı · teslim tarihi · kalite garantisi.</p>"}
  else {h="<h3>Teklif ve takip durumu</h3><ul class=\"timeline\">"+d.timeline.map(function(t){return "<li><span>"+esc(t[0])+"</span>"+esc(t[1])+"</li>"}).join("")+"</ul><p class=\"small muted\">Tüm tarih ve teklif numaraları simülasyondur.</p>"}
  $("#rfqBody").innerHTML=h;
  $("#rfqPrev").disabled=step===0; $("#rfqNext").disabled=step===STEPS.length-1;
}
$("#rfqSteps").addEventListener("click",function(e){var li=e.target.closest("li");if(li){step=+li.getAttribute("data-i");renderRfq()}});
$("#rfqSteps").addEventListener("keydown",function(e){if(e.key==="Enter"){var li=e.target.closest("li");if(li){step=+li.getAttribute("data-i");renderRfq()}}});
$("#rfqPrev").addEventListener("click",function(){if(step>0){step--;renderRfq()}});
$("#rfqNext").addEventListener("click",function(){if(step<STEPS.length-1){step++;renderRfq()}});
$$(".rfq-tabs button").forEach(function(b){b.addEventListener("click",function(){$$(".rfq-tabs button").forEach(function(x){x.classList.remove("on");x.setAttribute("aria-selected","false")});b.classList.add("on");b.setAttribute("aria-selected","true");cur=b.getAttribute("data-rfq");step=0;renderRfq()})});
renderRfq();

/* follow-up (simulation) */
var FU=[
 ["Örnek Mischtechnik GmbH","Almanya","Twinshaft redüktör (2 adet)","TKL-2026-118","03.11.2026","03.11.2026","13.11.2026","Takip zamanı geldi","due","Satış A","10. gün takip taslağını onayla"],
 ["Örnek Agro Sp. z o.o.","Polonya","Yem karma redüktörü 702 tip (40 adet)","TKL-2026-121","10.11.2026","14.11.2026","20.11.2026","Müşteri yanıtı bekleniyor","wait","Satış B","Teknik soruya verilen yanıtı teyit et"],
 ["Örnek Conveyor Ltd","Birleşik Krallık","Konveyör bant redüktörü (6 adet)","TKL-2026-124","12.11.2026","17.11.2026","—","Revize teklif isteniyor","rev","Satış A","Termin revizyonu için üretim planlamaya sor"],
 ["Örnek Gear Service BV","Hollanda","Özel helis dişli (100 adet)","RFQ-2026-014","—","21.11.2026","24.11.2026","Teknik incelemede","wait","Satış B","Mühendis değerlendirmesini bekle"],
 ["Örnek Hormigones S.L.","İspanya","Panmikser redüktörü (1 adet)","RFQ-2026-016","—","20.11.2026","25.11.2026","Eksik teknik bilgi bekleniyor","miss","Satış A","Çizim ve etiket için hatırlatma"],
 ["Örnek Mining s.r.o.","Çekya","Ağır hizmet tipi redüktör","TKL-2026-109","21.10.2026","31.10.2026","20.11.2026","Takip zamanı geldi","due","Satış A","20. gün son takip — karar zamanını sor"],
 ["Örnek Batching SRL","Romanya","Panmikser redüktörü (3 adet)","TKL-2026-102","07.10.2026","28.10.2026","—","Kazanıldı","won","Satış B","Teslimat sonrası memnuniyet notu"],
 ["Örnek Feed Systems AB","İsveç","Yem karma redüktörü (12 adet)","TKL-2026-098","30.09.2026","15.10.2026","—","Kaybedildi","","Satış B","Kayıp nedeni: termin — CRM'e işle"]
];
$("#fuTbl tbody").innerHTML=FU.map(function(r){return "<tr><td>"+esc(r[0])+"</td><td>"+esc(r[1])+"</td><td>"+esc(r[2])+"</td><td><code>"+esc(r[3])+"</code></td><td>"+r[4]+"</td><td>"+r[5]+"</td><td>"+r[6]+"</td><td><span class=\"pill "+r[8]+"\">"+esc(r[7])+"</span></td><td>"+esc(r[9])+"</td><td>"+esc(r[10])+"</td></tr>"}).join("");
var cnt=function(s){return FU.filter(function(r){return r[7]===s}).length};
$("#fuStats").innerHTML="<div><b>"+FU.length+"</b><span>açık + kapanan kayıt</span></div><div><b>"+cnt("Takip zamanı geldi")+"</b><span>takip zamanı gelen</span></div><div><b>"+(cnt("Eksik teknik bilgi bekleniyor")+cnt("Teknik incelemede"))+"</b><span>teknik aşamada</span></div><div><b>"+cnt("Revize teklif isteniyor")+"</b><span>revize teklif</span></div>";

/* ROI */
var SC={
 t:{rArastir:750,rUygun:50,rErisim:90,rYanit:3,rOlumlu:30,rNitelikli:50,rTeklif:50,rSatis:10,rSiparis:8000,rMarj:25,qAdet:20,qManuel:40,qAI:10,qKontrol:10,qSaat:20,qTakip0:60,qTakip1:85},
 o:{rArastir:750,rUygun:60,rErisim:92,rYanit:5,rOlumlu:35,rNitelikli:55,rTeklif:60,rSatis:15,rSiparis:12000,rMarj:28,qAdet:40,qManuel:45,qAI:8,qKontrol:8,qSaat:25,qTakip0:60,qTakip1:90},
 i:{rArastir:750,rUygun:70,rErisim:95,rYanit:7,rOlumlu:40,rNitelikli:60,rTeklif:65,rSatis:20,rSiparis:15000,rMarj:30,qAdet:60,qManuel:50,qAI:6,qKontrol:6,qSaat:30,qTakip0:60,qTakip1:95}
};
function v(id){var x=parseFloat($("#"+id).value);return isNaN(x)?0:x}
function setSc(k){Object.keys(SC[k]).forEach(function(id){$("#"+id).value=SC[k][id]});$$(".seg button").forEach(function(b){b.classList.toggle("on",b.getAttribute("data-sc")===k)});calc()}
function row(l,val,cls){return "<div class=\"row"+(cls?" "+cls:"")+"\"><span>"+l+"</span><b>"+val+"</b></div>"}
function calc(){
  var uy=v("rArastir")*v("rUygun")/100, er=uy*v("rErisim")/100, ya=er*v("rYanit")/100, ol=ya*v("rOlumlu")/100, ni=ol*v("rNitelikli")/100, te=ni*v("rTeklif")/100, sa=te*v("rSatis")/100;
  var ciro=sa*v("rSiparis"), kar=ciro*v("rMarj")/100;
  var sav=v("qAdet")*(v("qManuel")-v("qAI")-v("qKontrol"))/60, savE=sav*v("qSaat");
  var fu0=v("qTakip0"), fu1=v("qTakip1");
  $("#roiOut").innerHTML="<h4>Aylık tahmini huni (varsayım)</h4>"
   +row("Uygun bulunan firma",nf.format(uy))+row("Erişilen firma",nf.format(er))+row("Yanıt",nf1.format(ya))+row("Olumlu yanıt",nf1.format(ol))
   +row("Nitelikli satış fırsatı",nf1.format(ni))+row("Teklif talebi",nf1.format(te))+row("Satış (uzun vadede)",nf1.format(sa))
   +row("Satış başına brüt kâr","€"+nf.format(v("rSiparis")*v("rMarj")/100))
   +row("Aylık kohort brüt kârı (6–12 ayda)","€"+nf.format(kar),"big")
   +"<h4 style=\"margin-top:14px\">Teknik RFQ (aylık)</h4>"
   +row("Zaman tasarrufu",nf1.format(Math.max(sav,0))+" saat")+row("Operasyonel maliyet etkisi","€"+nf.format(Math.max(savE,0)))
   +row("Takip edilen teklif oranı","%"+nf.format(fu0)+" → %"+nf.format(fu1))
   +"<p class=\"warn\">Tümü varsayıma dayalı örnek hesaptır; gerçekleşmiş satış veya tasarruf değildir. Ermaksan'ın gerçek RFQ sayısı ve süreleriyle güncellenmelidir.</p>";
}
$$(".seg button").forEach(function(b){b.addEventListener("click",function(){setSc(b.getAttribute("data-sc"))})});
$$("#roi input").forEach(function(i){i.addEventListener("input",function(){$$(".seg button").forEach(function(b){b.classList.remove("on")});calc()})});
setSc("t");
})();
