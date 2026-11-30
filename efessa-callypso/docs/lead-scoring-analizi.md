# Lead Scoring Analizi

*Araştırma tarihi: 30.11.2026 · Veri: `data/potansiyel-musteriler.csv/.json` · Üretim: `tools/build_data.py`*

## Yöntem

| Bileşen | Maks. | Nasıl puanlandı |
|---|---|---|
| Ürün uyumu | 30 | Firmanın işlediği gıda ve proses adımlarının doğrulanmış EFESSA ürün gruplarıyla örtüşmesi |
| Faaliyet | 20 | Endüstriyel ölçek ve faaliyetin web sitesinden doğrulanması |
| Doğrulanmış sinyal | 20 | 2024–2026 tarihli, kaynaklı yatırım/kapasite/otomasyon haberi (tarihsiz veya eski sinyal düşük puan) |
| Karar verici erişimi | 10 | Şirket ölçeği, isimle doğrulanmış yönetici, yayımlı kurumsal kanal |
| Pazar | 10 | Hedef pazar puanından (S. Arabistan 10, Polonya/Romanya 9, BAE 7, BK 6, Almanya/Norveç 5, Hollanda/İspanya 4) |
| Veri kalitesi | 10 | Web sitesi erişimi, kaynak sayısı, MX kaydı, tarih doğrulaması |

Sınıflar: **A 80–100 · B 60–79 · C 40–59 · Düşük 0–39.** Puan bir *uygunluk* ölçüsüdür, satın alma olasılığı değildir. Eksik veri puanı düşürür ve kayıtta açıkça yazılır.

## Sayılar

- Apify ile taranan arama sonucu: **723** (80 sorgu, 485 benzersiz alan adı)
- Kayda alınıp incelenen şirket: **90**
- Doğrulanmış uygun: **67** · Kısmi doğrulama: **5** · Elenen: **18**
- Doğrulanmış uygunlarda sınıf dağılımı: A 14 · B 43 · C 10
- Tip dağılımı: Son kullanıcı 47 · Sistem entegratörü / proje partneri 4 · İthalatçı / distribütör 16
- Ülke dağılımı: Suudi Arabistan 11 · Polonya 11 · Norveç 11 · Romanya 9 · Birleşik Krallık 8 · Hollanda 6 · İspanya 5 · BAE 3 · Almanya 3
- Uygunluk / niyet ayrımı: Uygunluk + doğrulanmış yatırım sinyali: 17 · Uygunluk + doğrulanmamış sinyal: 6 · Uygunluk (aktif yatırım sinyali yok): 42 · Uygunluk (eski sinyal): 2

## En güçlü 10 şirket

| # | Şirket | Ülke | Tip | Ürün | Sinyal (tarih) | Puan |
|---|---|---|---|---|---|---|
| 1 | [Balady Poultry Co.](https://balady-sa.com/) | Suudi Arabistan | Son kullanıcı | Tavuk işleme | 98 milyon SAR değerinde yeni kesimhane sözleşmesi; günlük 500.000 kuş kapasite, toplam günlük kapasite 700.000… (2025-08-25) [kaynak](https://www.argaam.com/en/article/articledetail/id/1838569) | **94** A |
| 2 | [Tanmiah Food Company](https://tanmiah.com/) | Suudi Arabistan | Son kullanıcı | Tavuk işleme | Majmaa 2 birincil işleme tesisi açıldı (saatte 13.500 kuşa kadar, büyük kuş hattı) ve Dahna yem fabrikası devr… (2025-09-29) [kaynak](https://tanmiah.com/press_release/tanmiah-inaugurates-new-primary-processing-plant.php) | **94** A |
| 3 | [Cedrob S.A.](https://www.cedrob.com.pl/) | Polonya | Son kullanıcı | Tavuk işleme | Puszcza Miejska'da kesim, parçalama, paketleme ve fileto hatları, dondurma tünelleri ve depolar içeren 463 mil… (2025-03-28) [kaynak](https://www.cedrob.com.pl/aktualnosci/kolejne-inwestycje-cedrob-s-a-i-cedrob-porty) | **94** A |
| 4 | [Agricola Bacău](https://agricola.ro/) | Romanya | Son kullanıcı | Tavuk işleme | 2025 için 168 milyon lei yatırım bütçesi (2024'ün 2,5 katı): piliç kesimhanesinin genişletilmesi, yeni üretim … (2025-06-30) [kaynak](https://www.zf.ro/companii/agricola-bacau-are-168-mil-lei-pentru-investitii-in-2025-de-2-5-ori-22843645) | **93** A |
| 5 | [Zakłady Mięsne Brado-2 S.A.](https://brado-2.pl/) | Polonya | Son kullanıcı | Tavuk işleme | Tartım, sınıflandırma ve paketleme sistemleri, ERP entegrasyonu ve karkas parçalama hattının tam otomasyonu ya… (2025-09-15) [kaynak](https://mieso.com.pl/aktualnosci/automatyzacja-procesu-rozbioru-klucz-do-przewagi-konkurencyjnej-ubojni-drobiu-brado-2-s-a/) | **90** A |
| 6 | [Carmistin The Food Company](https://carmistin.ro/) | Romanya | Son kullanıcı | Tavuk işleme | Yaklaşık 80 milyon EUR yatırımla Frâncești'de güneydoğu Avrupa'nın en kapsamlı kanatlı üretim tesisi açıldı.… (2025-05-20) [kaynak](https://industriacarnii.ro/2025/05/20/carmistin-the-food-company-a-investit-aproape-80-mil-euro-in-cea-mai-complexa-unitate-de-productie-carne-pasare-din-sud-estul-europei/) | **90** A |
| 7 | [Cris-Tim Family Holding](https://cristim.ro/) | Romanya | Son kullanıcı | Ön hazırlama | 2026 için yaklaşık 226,8 milyon lei CAPEX bütçesi (şirket tarihinin en büyüğü); 2025-2030 için 890 milyon lei … (2026) [kaynak](https://financialintelligence.ro/cris-tim-family-holding-are-in-vedere-investitii-totale-de-aproximativ-2268-milioane-de-lei-in-2026/) | **89** A |
| 8 | [Avara Foods](https://www.avarafoods.co.uk/) | Birleşik Krallık | Son kullanıcı | Tavuk işleme | Üç yılda 100 milyon GBP'yi aşan yatırım: tesis yükseltmeleri, yeni nesil kesim kapasitesi ve yeni otomasyon.… (2026-09-16) [kaynak](https://www.avarafoods.co.uk/news/avara-announces-major-investment-in-british-food-production) | **88** A |
| 9 | [Al Ghurair Foods – KEZAD kanatlı tesisi](https://al-ghurair.com/) | BAE | Son kullanıcı | Tavuk işleme | 15,5 hektarlık kuluçkahane ve işleme tesisi inşaatı başladı; yıllık 10 milyon civciv ve 10.000 ton bitmiş ürün… (2024-11-25) [kaynak](https://www.foodbusinessmea.com/al-ghurair-foods-begins-construction-of-new-poultry-facility-in-abu-dhabi/) | **87** A |
| 10 | [Cranswick plc – Eye Fresh Poultry](https://cranswick.plc.uk/) | Birleşik Krallık | Son kullanıcı | Tavuk işleme | Eye tesisinde 56 milyon GBP kapasite genişlemesi başladı; 220 milyon GBP'lik yeni taze kanatlı tesisi için ima… (2026-11) [kaynak](https://s3.eu-west-1.amazonaws.com/cranswick-2021/Interim-statement-FY27-final.pdf) | **87** A |

## Tüm doğrulanmış uygun şirketler (puan bileşenleri)

| # | Şirket | Ülke | Tip | Ürün 30 | Faal. 20 | Sinyal 20 | KV 10 | Pazar 10 | Veri 10 | Toplam | Sınıf | Güvenilirlik |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Balady Poultry Co. | Suudi Arabistan | Son kullanıcı | 30 | 20 | 20 | 5 | 10 | 9 | **94** | A | Yüksek |
| 2 | Tanmiah Food Company | Suudi Arabistan | Son kullanıcı | 30 | 20 | 18 | 6 | 10 | 10 | **94** | A | Yüksek |
| 3 | Cedrob S.A. | Polonya | Son kullanıcı | 30 | 20 | 20 | 5 | 9 | 10 | **94** | A | Yüksek |
| 4 | Agricola Bacău | Romanya | Son kullanıcı | 30 | 20 | 20 | 5 | 9 | 9 | **93** | A | Yüksek |
| 5 | Zakłady Mięsne Brado-2 S.A. | Polonya | Son kullanıcı | 28 | 20 | 16 | 8 | 9 | 9 | **90** | A | Yüksek |
| 6 | Carmistin The Food Company | Romanya | Son kullanıcı | 30 | 20 | 16 | 5 | 9 | 10 | **90** | A | Yüksek |
| 7 | Cris-Tim Family Holding | Romanya | Son kullanıcı | 26 | 20 | 20 | 5 | 9 | 9 | **89** | A | Yüksek |
| 8 | Avara Foods | Birleşik Krallık | Son kullanıcı | 28 | 20 | 20 | 4 | 6 | 10 | **88** | A | Yüksek |
| 9 | Al Ghurair Foods – KEZAD kanatlı tesisi | BAE | Son kullanıcı | 30 | 20 | 16 | 5 | 7 | 9 | **87** | A | Yüksek |
| 10 | Cranswick plc – Eye Fresh Poultry | Birleşik Krallık | Son kullanıcı | 28 | 20 | 20 | 3 | 6 | 10 | **87** | A | Yüksek |
| 11 | JBS (Seara) – Cidde işleme tesisi | Suudi Arabistan | Son kullanıcı | 26 | 20 | 18 | 3 | 10 | 8 | **85** | A | Orta |
| 12 | Zakład Mięsny Marciniszyn | Polonya | Son kullanıcı | 24 | 18 | 18 | 6 | 9 | 7 | **82** | A | Orta |
| 13 | Benedek | Romanya | Son kullanıcı | 24 | 18 | 16 | 7 | 9 | 8 | **82** | A | Orta |
| 14 | Al Watania Poultry | Suudi Arabistan | Son kullanıcı | 30 | 20 | 10 | 4 | 10 | 7 | **81** | A | Orta |
| 15 | Zakłady Mięsne Kozłowski | Polonya | Son kullanıcı | 22 | 18 | 14 | 6 | 9 | 7 | **76** | B | Orta |
| 16 | heristo AG | Almanya | Son kullanıcı | 24 | 18 | 18 | 3 | 5 | 8 | **76** | B | Orta |
| 17 | Nova Sea (Mowi grubu) | Norveç | Son kullanıcı | 22 | 20 | 16 | 3 | 5 | 9 | **75** | B | Yüksek |
| 18 | Almarai (Alyoum kanatlı) | Suudi Arabistan | Son kullanıcı | 26 | 20 | 8 | 3 | 10 | 7 | **74** | B | Orta |
| 19 | Al Kabeer Group | BAE | Son kullanıcı | 28 | 20 | 6 | 4 | 7 | 7 | **72** | B | Orta |
| 20 | Transavia | Romanya | Son kullanıcı | 30 | 20 | 0 | 4 | 9 | 8 | **71** | B | Orta |
| 21 | Addoha Poultry Company | Suudi Arabistan | Son kullanıcı | 28 | 20 | 0 | 5 | 10 | 7 | **70** | B | Orta |
| 22 | Taryah Poultry | Suudi Arabistan | Son kullanıcı | 28 | 20 | 0 | 5 | 10 | 7 | **70** | B | Orta |
| 23 | Drob-Bogs | Polonya | Son kullanıcı | 28 | 20 | 0 | 5 | 9 | 8 | **70** | B | Orta |
| 24 | Sokołów S.A. | Polonya | Son kullanıcı | 24 | 20 | 6 | 3 | 9 | 7 | **69** | B | Orta |
| 25 | DEINTK GmbH | Suudi Arabistan | Sistem entegratörü / proje partneri | 24 | 18 | 0 | 8 | 10 | 8 | **68** | B | Orta |
| 26 | Polskamp S.A. | Polonya | Son kullanıcı | 26 | 20 | 0 | 5 | 9 | 8 | **68** | B | Orta |
| 27 | ALL 4 MEAT | Romanya | İthalatçı / distribütör | 24 | 18 | 0 | 8 | 9 | 9 | **68** | B | Yüksek |
| 28 | Salten Aqua | Norveç | Son kullanıcı | 24 | 18 | 8 | 5 | 5 | 8 | **68** | B | Orta |
| 29 | Abelvær Filetfabrikk | Norveç | Son kullanıcı | 28 | 18 | 0 | 7 | 5 | 9 | **67** | B | Yüksek |
| 30 | Vågen Seafoods | Norveç | Son kullanıcı | 28 | 18 | 0 | 7 | 5 | 9 | **67** | B | Yüksek |
| 31 | Edmark | Polonya | Son kullanıcı | 26 | 16 | 0 | 7 | 9 | 8 | **66** | B | Orta |
| 32 | Gafoor Poultry | Birleşik Krallık | Son kullanıcı | 28 | 18 | 2 | 6 | 6 | 6 | **66** | B | Düşük |
| 33 | Esbro | Hollanda | Son kullanıcı | 28 | 20 | 0 | 6 | 4 | 8 | **66** | B | Orta |
| 34 | Van den Bor Pluimvee | Hollanda | Son kullanıcı | 28 | 20 | 0 | 6 | 4 | 8 | **66** | B | Orta |
| 35 | Bürger GmbH | Almanya | Son kullanıcı | 16 | 14 | 18 | 4 | 5 | 8 | **65** | B | Orta |
| 36 | Inka AS | Norveç | Son kullanıcı | 26 | 18 | 0 | 7 | 5 | 9 | **65** | B | Yüksek |
| 37 | Halwani Bros | Suudi Arabistan | Son kullanıcı | 26 | 16 | 0 | 5 | 10 | 7 | **64** | B | Orta |
| 38 | Jur-Kur Brzozowscy | Polonya | Son kullanıcı | 24 | 16 | 0 | 7 | 9 | 8 | **64** | B | Orta |
| 39 | Heijs Groep | Hollanda | Son kullanıcı | 28 | 20 | 0 | 5 | 4 | 7 | **64** | B | Orta |
| 40 | Siniora Food Industries (UAE) – Diamond Meat Processing | BAE | Son kullanıcı | 26 | 18 | 0 | 5 | 7 | 7 | **63** | B | Orta |
| 41 | INFOMEAT | Polonya | Sistem entegratörü / proje partneri | 20 | 16 | 0 | 9 | 9 | 9 | **63** | B | Yüksek |
| 42 | Utilaje Carne | Romanya | İthalatçı / distribütör | 22 | 16 | 0 | 8 | 9 | 8 | **63** | B | Orta |
| 43 | Imark Sistem | Romanya | Sistem entegratörü / proje partneri | 22 | 16 | 0 | 7 | 9 | 9 | **63** | B | Yüksek |
| 44 | Aquascot | Birleşik Krallık | Son kullanıcı | 24 | 18 | 0 | 6 | 6 | 9 | **63** | B | Yüksek |
| 45 | Inwestpol-Consulting Sp. z o.o. | Polonya | İthalatçı / distribütör | 22 | 16 | 0 | 7 | 9 | 8 | **62** | B | Orta |
| 46 | The Food Machinery Company | Birleşik Krallık | İthalatçı / distribütör | 22 | 18 | 0 | 7 | 6 | 9 | **62** | B | Yüksek |
| 47 | Windsor Food Machinery | Birleşik Krallık | İthalatçı / distribütör | 22 | 18 | 0 | 7 | 6 | 9 | **62** | B | Yüksek |
| 48 | Filetfabrikken | Norveç | Son kullanıcı | 26 | 16 | 0 | 7 | 5 | 8 | **62** | B | Orta |
| 49 | Hardanger Seafood | Norveç | Son kullanıcı | 24 | 18 | 0 | 7 | 5 | 8 | **62** | B | Orta |
| 50 | Cermaq Norway | Norveç | Son kullanıcı | 22 | 18 | 6 | 3 | 5 | 8 | **62** | B | Orta |
| 51 | Neerlandia Urk | Hollanda | Son kullanıcı | 24 | 18 | 0 | 6 | 4 | 9 | **61** | B | Yüksek |
| 52 | Sinkaberg AS | Norveç | Son kullanıcı | 24 | 18 | 0 | 6 | 5 | 8 | **61** | B | Orta |
| 53 | SalMar ASA | Norveç | Son kullanıcı | 22 | 20 | 2 | 3 | 5 | 9 | **61** | B | Yüksek |
| 54 | Van Uhm Food Processing | Hollanda | İthalatçı / distribütör | 22 | 18 | 0 | 7 | 4 | 9 | **60** | B | Yüksek |
| 55 | Jofersa | İspanya | İthalatçı / distribütör | 22 | 18 | 0 | 7 | 4 | 9 | **60** | B | Yüksek |
| 56 | Dordal SA | İspanya | İthalatçı / distribütör | 22 | 18 | 0 | 7 | 4 | 9 | **60** | B | Yüksek |
| 57 | JIX Food Solutions | İspanya | İthalatçı / distribütör | 22 | 18 | 0 | 7 | 4 | 9 | **60** | B | Yüksek |
| 58 | Lerøy Seafood Group | Norveç | Son kullanıcı | 22 | 20 | 0 | 3 | 5 | 9 | **59** | C | Yüksek |
| 59 | HEIFO GmbH | Almanya | İthalatçı / distribütör | 20 | 16 | 0 | 7 | 5 | 9 | **57** | C | Yüksek |
| 60 | Clegg Food Projects | Birleşik Krallık | Sistem entegratörü / proje partneri | 18 | 16 | 0 | 7 | 6 | 9 | **56** | C | Yüksek |
| 61 | National Aquaculture Group (NAQUA) | Suudi Arabistan | Son kullanıcı | 18 | 14 | 0 | 4 | 10 | 8 | **54** | C | Orta |
| 62 | Urrutibeazcoa | İspanya | İthalatçı / distribütör | 18 | 16 | 0 | 7 | 4 | 9 | **54** | C | Yüksek |
| 63 | First Food Machinery | Birleşik Krallık | İthalatçı / distribütör | 16 | 14 | 0 | 7 | 6 | 8 | **51** | C | Orta |
| 64 | InnoTec Food | İspanya | İthalatçı / distribütör | 16 | 14 | 0 | 7 | 4 | 8 | **49** | C | Orta |
| 65 | SITCO (Safe Industrial Trading) | Suudi Arabistan | İthalatçı / distribütör | 12 | 10 | 0 | 7 | 10 | 8 | **47** | C | Orta |
| 66 | Stelas Consulting | Romanya | İthalatçı / distribütör | 12 | 10 | 0 | 7 | 9 | 8 | **46** | C | Orta |
| 67 | IB-Solutions | Hollanda | İthalatçı / distribütör | 12 | 14 | 0 | 7 | 4 | 7 | **44** | C | Orta |

## Kısmi doğrulama (listeye alınmadı)

- **Sysco GB – yeni et üretim tesisi** (Birleşik Krallık): Kaynak sayfa otomatik erişimde açılmadı. — [kaynak](https://meatmanagement.com/news/sysco-gb-to-open-28m-manufacturing-facility/86623.article)
- **Dairytech Middle East** (BAE): Web sitesi otomatik erişimi engelledi (403); temsil edilen markalar doğrulanamadı. — [kaynak](https://dairytechmiddleeast.com/machinery_solutions_meat_processing.html)
- **Casa de Comerț Unirea** (Romanya): Kesimhane satın alma niyeti (Mayıs 2023) – güncelliği yok. — [kaynak](https://www.profit.ro/povesti-cu-profit/agribusiness/casa-de-comert-unirea-intentioneaza-s)
- **CABOMAR** (İspanya): LinkedIn paylaşımında milyonluk yatırımla yeni hat; birincil kaynak bulunamadı. — [kaynak](https://es.linkedin.com/posts/javier-rodr%C3%ADguez-m%C3%A1rquez-7191a719_c)
- **Interfood Technology** (Birleşik Krallık): Web sitesi erişilemedi. — [kaynak](https://interfoodtechnology.com/)

## Elenenler (müşteri gibi gösterilmedi)

| Şirket | Ülke | Neden |
|---|---|---|
| Szlachet-Stal | Polonya | Rakip üretici – Rakip üretici – müşteri listesinden çıkarıldı. |
| Meyn Food Processing Technology | Hollanda | Rakip üretici – Rakip. |
| Jansen Techniek | Hollanda | Rakip üretici – Kendi makinelerini üretiyor. |
| Foodmate B.V. | Hollanda | Rakip üretici |
| KRONEN GmbH | Almanya | Rakip üretici |
| Seydelmann KG | Almanya | Rakip üretici |
| Handtmann Maschinenvertrieb | Almanya | Rakip üretici |
| Glass GmbH | Almanya | Rakip üretici |
| TALSA | İspanya | Rakip üretici |
| MAINCA | İspanya | Rakip üretici |
| Globsib S.R.L. | Romanya | Rakip üretici |
| Fanar Al Khaleej | BAE | Rakip/ilgisiz üretici – Et/tavuk dışı makine üreticisi. |
| Emvees Technologies | BAE | İlgisiz faaliyet – Proses makinesi alıcısı değil. |
| FAG Bremen | Almanya | İlgisiz faaliyet – Arama sonucunda makine satıcısı görünüyordu; site kontrolünde toptancı olduğu görüldü. |
| MCE Limited | Birleşik Krallık | İlgisiz faaliyet |
| W. van der Meer en Zonen | Hollanda | Faaliyet durdu |
| Grieg Seafood (Norveç) | Norveç | Sahiplik değişikliği / doğrulanamadı – Sahiplik değişti; web sitesi erişilemedi. |
| ERY Food Machinery | — | İkinci el / rakip marka ticareti – İkinci el rakip marka ticareti; ülke teyit edilemedi. |

## Eksik veri ve kullanım uyarıları

- Kişi e-postası **üretilmedi ve doğrulanmadı**. 'MX mevcut' yalnızca alan adının e-posta alabildiğini gösterir.
- Karar verici isimleri yalnızca sektör basını veya şirket sitesinde açıkça geçtiğinde yazıldı (2 kayıt). Diğerlerinde departman/pozisyon önerildi.
- Büyük gruplarda (Almarai, JBS, Lerøy, Cranswick) ana hat tedarikçisi seçilmiş olabilir; tamamlayıcı ekipman konumlaması önerilir.
