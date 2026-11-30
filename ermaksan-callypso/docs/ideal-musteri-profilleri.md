# İdeal Müşteri Profilleri (ICP)

Araştırma tarihi: 30.11.2026. Profiller, Ermaksan'ın resmi ürün ve sektör sayfaları ile Apify araştırmasında doğrulanan firma tipleri (bkz. `data/potansiyel-musteriler.csv`) üzerinden kurulmuştur.

## ICP 1 — Endüstriyel OEM üreticisi
- **Tanım:** Kendi makinelerinde dişli, redüktör veya kaplin kullanan; bu bileşenlerin bir kısmını dışarıdan tedarik eden üretici (vinç, kaldırma, konveyör, kırıcı, haddehane ekipmanı, parçalayıcı/shredder).
- **Ölçek:** 50–1.000 çalışan; seri veya küçük seri üretim.
- **Eşleşen Ermaksan ürünü:** Ağır hizmet tipi ve özel grup redüktörler, planet redüktörler, kule dönüş redüktörü, shredder redüktörü, özel dişli (helis, konik, spiral konik, çember, kremayer).
- **Satın alma birimi:** Strategic Sourcing / Purchasing (seri), Engineering (teknik onay).
- **Karar vericiler:** Head of Procurement / Strategic Sourcing Manager; Engineering Manager / Mechanical Design Engineer (teknik); büyük firmada Category Manager (Drive Components).
- **Satın alma kriterleri:** Çizime uygunluk, kalite sınıfı (ISO 1328 / DIN 3962), ısıl işlem ve sertlik raporu, EN 10204 3.1 sertifikası, termin güvenilirliği, toplam maliyet, ikinci kaynak (dual sourcing) olabilme.
- **İlk temas yaklaşımı:** "İkinci kaynak / çizime göre özel dişli ve redüktör" — numune parça veya tek bir çizim üzerinden teklif önerisi.

## ICP 2 — Distribütör ve ithalatçı
- **Tanım:** Dişli kutusu, redüktör, kaplin ve güç aktarım parçası satan, servis veren distribütörler (power transmission distributor / Antriebstechnik Händler).
- **Eşleşen ürün:** Standart redüktör serileri (planet EMS, dirsekli, ayaklı), kaplinler (dişli, elastik, turbo hidrolik), yedek dişliler.
- **Satın alma birimi:** Product / Category Management, Purchasing.
- **Karar vericiler:** Managing Director / Owner (küçük-orta), Product Manager – Gearboxes, Purchasing Manager.
- **Kriterler:** Marj, stok/termin, teknik doküman (katalog, 3D model), garanti ve yedek parça desteği, marka çakışması (mevcut temsil ettiği markalar).
- **İlk temas:** Özel/ağır hizmet ihtiyaçları için "mevcut portföyünüzü tamamlayan Türk üretici" — markasız/özel üretim (private label) veya proje bazlı tedarik.
- **Not:** Distribütörler genellikle Avrupalı büyük markaları (SEW, Flender, Bonfiglioli, NORD…) temsil eder; doğrudan rakip değillerdir ancak marka çakışması nedeniyle "tamamlayıcı ürün" konumlandırması gerekir.

## ICP 3 — Sektöre özel makine üreticisi
- **Tanım:** Beton mikseri / beton santrali, yem karma vagonu, gübre dağıtıcı, balya parçalayıcı, konveyör veya madencilik ekipmanı üreticisi.
- **Eşleşen ürün:** Twinshaft, panmikser, planet (ahtopot), transmikser, yem karma (302–1002 tip), katı gübre römorku, balya parçalama, konveyör bant, helezon redüktörleri.
- **Satın alma birimi:** Purchasing + R&D / Engineering (yeni model geliştirme).
- **Karar vericiler:** Purchasing Manager / Einkaufsleiter / Kierownik Zakupów; Technical Director / R&D Manager; KOBİ'lerde Managing Director / Owner.
- **Kriterler:** Mevcut redüktörle bağlantı ölçüsü uyumu, tork/oran, dayanım (saha arızası), fiyat, termin, yedek parça sürekliliği.
- **İlk temas:** Ürüne birebir referans: "yem karma vagonlarınız için 702/1002 tip dirsekli ve planet redüktörler" — yeni model veya mevcut tedarikçiye alternatif teklif.
- **Pilot için öncelikli ICP.**

## ICP 4 — Endüstriyel bakım ve modernizasyon şirketi
- **Tanım:** Redüktör/dişli kutusu tamir, revizyon ve yenileme yapan servis firmaları (gearbox repair / Getriebeinstandsetzung).
- **Eşleşen ürün:** Çizime veya numuneye göre yedek dişli (helis, konik, spiral konik, çavuş, sonsuz), yeniden üretim (reverse engineering) parçaları, komple ağır hizmet redüktör değişimi.
- **Satın alma birimi:** Operations / Workshop, Purchasing.
- **Karar vericiler:** Service / Workshop Manager, Technical Manager, Purchasing Manager.
- **Kriterler:** Hız (acil arızalar), numuneden ölçü alma, malzeme ve ısıl işlem eşdeğerliği, küçük adet esnekliği.
- **İlk temas:** "Eski / üretimi durmuş redüktörler için numuneye göre dişli üretimi" — kapasite ve termin odaklı.
- **Not:** Bazı servis firmaları kendi dişli üretimine sahiptir; bunlar rakip veya alt yüklenici olabilir. Veri setinde bu durum "rakip olabilir — dış kaynak ihtimali doğrulanmalı" notuyla işaretlenmiştir.

## Karar verici seçimi (şirket büyüklüğüne göre)
| Şirket tipi | 1. temas | Teknik onay | Nihai karar |
|---|---|---|---|
| <50 çalışan, sahip yönetimli | Managing Director / Owner | Technical Director | Owner |
| 50–500 çalışan OEM | Purchasing Manager | Engineering / R&D Manager | Purchasing + Technical Director |
| >500 çalışan / grup | Strategic Sourcing / Category Manager (drive components) | Mechanical Design Engineer | Category Manager + Supplier Quality |
| Distribütör | Product Manager – Gearboxes | Application Engineer | Managing Director |
| Bakım şirketi | Workshop / Service Manager | Technical Manager | Managing Director |
