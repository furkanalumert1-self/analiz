# EFESSA Şirket ve Ürün Analizi

*Hazırlayan: CallypsoTech · Araştırma tarihi: 30.11.2026 · Kaynaklar: efessa.com (sayfalar + sitenin kendi ürün API'si), kamuya açık dizin ve profil kayıtları*

## 1. Şirket özeti (doğrulanan)

| Alan | Bilgi | Kaynak |
|---|---|---|
| Unvan | EFESSA Makine Ticaret Limited Şirketi | efessa.com/about_us |
| Kuruluş / merkez | 2008, Bandırma (Balıkesir) | efessa.com/about_us |
| Üretim alanı | 2.500 m² kapalı alan | efessa.com/about_us |
| Faaliyetler | Makine satışı, imalatı, montajı, devreye alma, teknik servis ve proje danışmanlığı | efessa.com/about_us |
| Ar-Ge | Geçmişte 3 TÜBİTAK projesi; yeni dönemde 1 KOSGEB ve 2 TÜBİTAK projesi onaylı | efessa.com/about_us |
| Anahtar teslim kapsam | Balık işleme tesisleri, tavuk işleme tesisleri, salam-sosis ve formlanmış ürün hatları, otomatik paketleme ve robotik hat sonu | efessa.com/about_us |
| Yayımlanan iddialar | "30 yıllık sektörel tecrübe", "900'den fazla başarılı proje", "10 dakikada geri dönüş" | efessa.com ana sayfa (EFESSA beyanı; bağımsız doğrulama yok) |
| Uluslararası bağlantılar | İletişim sayfasında Türkiye, Çin, Danimarka, Almanya, Brezilya, Tayvan ve İspanya "ofis ve ekipler" olarak listeleniyor; Hakkımızda sayfası "uluslararası anlaşmalar sayesinde tek tedarikçiden tüm ekipman" diyor | efessa.com/contact |
| Site dilleri | Ürün veritabanında Türkçe, İngilizce, Arapça, Farsça, Rusça ad alanları var | efessa.com ürün API'si |
| Fuar | VIV Select Türkiye ve Foteg İstanbul (24–26 Nisan) katılımı blogda yer alıyor | efessa.com/blog |
| İlgili yönetici | Önder Sarıbaş – kamuya açık profillerde EFESSA Genel Müdürü olarak geçiyor | LinkedIn, RocketReach, turkishexporter.com.tr |

> Not: Turkishexporter kaydında kuruluş yılı 2006 olarak geçiyor; resmi site 2008 diyor. Toplantıda teyit edilmeli (bkz. `dogrulanamayan-bilgiler.md`).

## 2. Ürün portföyü (efessa.com ürün API'si, 206 kalem)

| Kategori (doğrulandı) | Kalem | Doğrulanan alt ürün grupları |
|---|---|---|
| Balık işleme | 6 | Kafa kesme (EFEF), kafa kesme + iç alma (EFEFG), somon fileto (EFEBF-1, EFSF-1), **EFPB-2 Pinbone** (16–20 fileto/dk, kılçığın ~%80–85'i), alabalık iç alma |
| Tavuk işleme | ~95 | Kasa kabul ve yıkama, **helal kesim sistemleri**, kesim (bayıltma, kesici, haşlama, yolma, ayak kesme), taşlık temizleme, iç organ alma (eviscerator, karaciğer/kalp/akciğer çıkarıcılar), soğutma (burgu soğutucu, salamura enjektörü, vakum tumbler), parçalama hatları, göğüs kemik sıyırma (**Prime**: saatte 3.600 kemikli göğüs; Compact), bütün but kemik sıyırma (Da Vinci), vakum transfer, IQF besleme, tartım ve sınıflandırma (multihead tartı), otomatik yeniden askılama, bütün tavuk paketleme |
| Dilimleme ve porsiyonlama | 10 | **Akıllı porsiyon kesici** (tek/çift şerit; 2D/3D ölçüm, 90°/60°/45° kesim), akıllı yatay dilimleyici, porsiyon doğrayıcı, şerit kesici, şablon dilimleyici, yassılaştırma, et yumuşatıcı |
| İleri işlem | ~45 | Kaplama (batter, drum batter, preduster, **MultiDrum Breader** >2.000 kg/sa), form makineleri (drum former, çoklu form PRO/V/IV/II), fritöz, lineer ve spiral fırın, spiral/tünel/plaka/salamura duşlu dondurucular, ekstrüzyon, kontakt pişirici |
| Ön hazırlama | ~30 | Vakum dolum, donuk et kırıcı, çift/tek vidalı kıyma, Great Wall çift klips, kuter / vakum kuter, separatör (MSM), mikser / **vakum mikser** (50–3000 L), tumbler, tütsü fırını, enjektör, emülsifiye, pastörizasyon, MDM paketleme |
| Paketleme | ~18 | Streç (naked/hızlı/orta), file torba, sebze paketleme, MAP, kombinasyon tartı, etiketleme, klips, **termoform vakum paketleme** |
| Robotik otomasyon | 3 | **Paletleme robotları** (3 model, 5–12 adet/dk, 16–30 kg), Delta-1/Delta-2 pick & place |

Prompt'ta sayılan alt ürünlerin durumu: filetolama ✅, deri alma ✅ (kategori metninde), kesimhane ✅, parçalama ✅, pişirme ✅, soğutma ✅, mikser ✅, vakum paketleme ✅, paletleme ✅ — hepsi sitede doğrulandı.

## 3. Kendi üretimi / temsilcilik / proje tedariki

Ürün API'sinde tüm kalemler aynı üretici kimliğiyle (`manufacturer_id = 1`) kayıtlı; bu nedenle ayrım **veriden yapılamıyor**. Göstergeler:

| Gösterge | Yorum (tahmin) |
|---|---|
| "EF" önekli balık makineleri (EFEF, EFEFG, EFEBF, EFSF, EFPB) ve 2.500 m² üretim alanı, TÜBİTAK projeleri | Büyük olasılıkla **kendi üretimi** |
| "Great Wall Double-Clipper", "Da Vinci", "Prime/Compact" gibi marka/model adları; Çin, Tayvan, Danimarka, Brezilya bağlantıları | Büyük olasılıkla **temsilcilik / OEM tedarik** |
| "Anahtar teslim tesis", "tek tedarikçiden tüm ekipman" | **Proje tedariki / entegrasyon** |

**Toplantı sorusu:** Hangi ürünler kendi üretimi, hangileri temsilcilik; temsil edilen markalar için bölge (ülke) kısıtı var mı? Bu cevap hangi ülkelere hangi ürünle gidileceğini doğrudan değiştirir.

## 4. Ürün bazında kullanım – alıcı – karar verici – pazar – değer önerisi

| Ürün grubu | Kullanım | Alıcı tipi | Karar verici | Öncelikli pazar | Değer önerisi (kanıtlanmamış fayda vaadi yok) |
|---|---|---|---|---|---|
| Tavuk kesim–iç organ–soğutma hattı + helal kesim | Kesimhane birincil işleme | Entegre piliç üreticileri, yeni kesimhane yatırımcıları | Plant/Operations Director, Technical Director, CapEx/Project Manager, Procurement | Suudi Arabistan, BAE, Polonya, Romanya | Tek tedarikçiden komple hat + kurulum/servis; helal kesim sistemi portföyde |
| Göğüs/but kemik sıyırma, parçalama, tartım-sınıflandırma | İkincil işleme, katma değer | Orta-büyük kesimhaneler | Production Manager, Engineering Manager | Polonya, Romanya, Suudi Arabistan | Prime: saatte 3.600'e kadar kemikli göğüs (üretici verisi) |
| Akıllı porsiyon kesici, yatay dilimleyici | Sabit ağırlıklı porsiyon (tavuk, balık, kırmızı et) | Porsiyon/foodservice tedarikçileri, işleyiciler | Production Manager, QA, Technical Director | BK, Polonya, BAE | Yazılımla hesaplanan kesim uzunluğu, açılı kesim (üretici verisi) |
| İleri işlem (kaplama, form, fritöz, spiral fırın/dondurucu) | Nugget, schnitzel, burger, hazır ürün | Katma değerli ürün üreticileri | Operations Director, Project Manager | Suudi Arabistan, BAE, Romanya | Tek hatta kaplama-pişirme-dondurma |
| Ön hazırlama (mikser, kıyma, kuter, dolum, klips, tütsü) | Salam, sosis, formlanmış ürün | Şarküteri üreticileri | Production Manager, Technical Director | Romanya, Polonya, Suudi Arabistan | "Salam, sosis ve formlanmış ürün hatları" anahtar teslim |
| Balık işleme (kafa kesme, iç alma, fileto, pinbone) | Somon/alabalık işleme | Somon/alabalık işleyicileri | Plant Manager, Production Manager | Norveç, BK (İskoçya), Hollanda | EFPB-2: 16–20 fileto/dk (üretici verisi) |
| Paketleme (MAP, termoform, multihead) | Hat sonu | Tüm işleyiciler | Production/Packaging Manager | Tüm pazarlar | Tartım + paketleme tek kaynaktan |
| Robotik (paletleme, delta) | Hat sonu otomasyonu | Orta-büyük üreticiler, entegratörler | Engineering Manager, Automation Manager | Polonya, Romanya, BK | İş gücü ihtiyacını azaltmaya yönelik çözüm |

## 5. Toplantı soruları olarak kaydedilen kısıtlar
1. Temsil edilen markalarda coğrafi satış kısıtı var mı (özellikle AB ve Körfez)?
2. CE belgesi hangi ürünlerde mevcut? (AB ve BK pazarı için kritik; UKCA durumu)
3. Helal kesim sistemleri için hangi ülkelerde referans var?
4. Yurt dışında servis nasıl veriliyor (kendi ekip / yerel partner)?
5. Mevcut distribütör veya bayi olan ülkeler hangileri? (Bu ülkelerde doğrudan alıcıya gitmek kanal çatışması yaratabilir.)
