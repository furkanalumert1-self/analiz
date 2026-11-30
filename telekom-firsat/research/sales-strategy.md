# Müşteri Bulma ve Satış Stratejisi (En İyi 5)

Potansiyel müşteri listesi (ürün başına 20+ şirket, toplam 101 satır) **gizlidir**: `research/potential-customers.csv` (git dışı). Listedeki "neden" alanları kamuya açık bilgiye dayanır; "(varsayım)" ile işaretlenenler doğrulanmalıdır. Kişi verisi toplanmamıştır.

Genel kurallar:
- Cold email B2B adreslerine; 6563 sayılı Kanun ve Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik kapsamında **ret (opt-out) bağlantısı** ve gönderici kimliği her iletide bulunmalı; tacir/esnafa gönderimde önceden onay istisnası ve İYS yükümlülükleri hukukçuyla teyit edilmeli (bkz. regulatory-analysis.md).
- Kişisel e-posta adresi toplamak için Apify kullanılmaz; Apify yalnızca şirket düzeyi araştırma (iş ilanları, web siteleri) içindir.

---

## 1. KayıtGüvence

- **ICP:** Kayıt yükümlülüğü olan, 100–3.000 koltuklu çağrı merkezi; Avaya/Genesys/Cisco + Verint/NICE veya yerli kayıt.
- **Sektörler:** Bankacılık, sigorta, aracı kurum, BPO, enerji, telekom.
- **Büyüklük:** 500+ çalışan. 
- **Unvanlar:** Çağrı Merkezi Teknoloji Müdürü, Ses ve İletişim Altyapı Müdürü, Uyum Müdürü, Bilgi Güvenliği Müdürü, BPO Teknoloji Direktörü.
- **Apollo filtreleri:** Konum = Türkiye; Sektör = Banking, Insurance, Financial Services, Outsourcing/Offshoring; Çalışan = 500+; Unvan anahtar kelime = "çağrı merkezi", "contact center", "ses", "telekom", "uyum", "compliance"; Teknoloji = Avaya, Genesys, Verint, NICE.
- **LinkedIn Sales Navigator:** Geography Türkiye; Industry Banking/Insurance/BPO; Function IT, Operations; Title "Contact Center", "Çağrı Merkezi", "Telephony", "Voice"; Seniority Manager+.
- **Apify sorguları:** `site:linkedin.com/jobs Verint Türkiye`, `"çağrı kayıt" "Verint" iş ilanı`, `"Avaya" "çağrı merkezi" mühendis ilanı İstanbul`, Google: `"kayıt sistemi" ihale çağrı merkezi`.
- **Satın alma sinyalleri:** Verint/NICE/Avaya bilen mühendis ilanları; Avaya'dan buluta geçiş haberi; KVKK cezası haberleri; yeni BPO sözleşmesi.
- **Kanallar:** Doğrudan; Avaya/Genesys entegratörleri (KoçSistem vb.) ile yeniden satış; ÇMD/sektör etkinlikleri.
- **Satış döngüsü:** 2–6 ay (banka); 1–2 ay (BPO, orta ölçek).
- **Demo stratejisi:** Müşterinin bir günlük CDR + kayıt listesi (CSV, maskelenmiş) ile çevrimdışı rapor: "Dün X çağrıda kayıt yok."
- **Pilot modeli:** 30 gün, tek site, salt-okunur erişim; başarı ölçütü: kayıt kaybı oranı raporu + 1 bulunmuş sorun. Pilot sonrası yıllık sözleşmede kurulum ücretinden düşülür.

**Cold email (Türkçe, ≤100 kelime):**
> Konu: Dünkü çağrıların hepsi kaydedildi mi?
>
> Merhaba [Ad], kayıt sistemleri yalnızca aldıkları çağrıyı raporlar; kaydı hiç oluşmayan, sessiz ya da tek kanallı kayıtlar genellikle bir şikâyet veya denetimde fark edilir.
> KayıtGüvence, santral kayıtlarınızı (Avaya/Genesys/Cisco) kayıt sisteminizle (Verint/NICE/yerli) her gün otomatik eşleştirip eksik ve bozuk kayıtları raporlar; veri kurumunuzdan çıkmaz.
> Maskelenmiş bir günlük örnekle 48 saatte ücretsiz kayıt bütünlüğü raporu çıkarabiliriz. 20 dakikalık bir görüşmeye uygun musunuz?
> [İmza] · Bu tür e-posta istemiyorsanız yanıtlamanız yeterli.

## 2. HatNabzı

- **ICP:** 444/0850 hattı ile yüksek hacimli müşteri hizmeti veren, IVR'ı sık değişen kurumlar.
- **Sektörler:** E-ticaret, havayolu, enerji/doğalgaz, telekom, perakende, fintek, banka, sigorta.
- **Büyüklük:** 200+ çalışan.
- **Unvanlar:** Müşteri Deneyimi Direktörü, CC Operasyon Müdürü, IVR/Self-servis Ürün Sahibi, NOC Müdürü.
- **Apollo:** Türkiye; Industry Retail, E-commerce, Airlines, Utilities, Telecommunications; Unvan "müşteri deneyimi", "customer experience", "IVR", "çağrı merkezi operasyon".
- **Sales Navigator:** Title "Customer Experience", "Müşteri Deneyimi", "IVR"; Company headcount 201+.
- **Apify sorguları:** Google `"444" müşteri hizmetleri site:com.tr`, `"0850" çağrı merkezi`, şikayetvar.com üzerinde "çağrı merkezine ulaşılamıyor" + marka (şikâyet hacmi sinyali; yalnızca toplu sayım, kişisel veri yok).
- **Sinyaller:** Şikâyet platformlarında "hatta ulaşılamıyor" artışı, IVR/self-servis ürün sahibi ilanları, kampanya dönemleri.
- **Kanallar:** Doğrudan; bulut santral sağlayıcılarıyla ortaklık; CX konferansları.
- **Döngü:** 2–6 hafta. **Demo:** Müşterinin numarasının izinle 7 günlük ücretsiz izleme raporu. **Pilot:** 14 gün ücretsiz, 3 numara.

**Cold email:**
> Konu: 444 hattınız dün gece 02:10'da cevap verdi mi?
>
> Merhaba [Ad], müşteri hizmetleri hattındaki arızalar (kapalı menü, ölü hava, yanlış yönlendirme) çoğu zaman müşteri şikâyetiyle öğreniliyor.
> HatNabzı numaralarınızı gün boyu gerçek telefon hattından arar, IVR adımlarını ve ses kalitesini ölçer, sorun olduğunda dakikalar içinde uyarır. Entegrasyon gerekmez.
> İzninizle bir numaranızı 7 gün ücretsiz izleyip raporu paylaşabiliriz. İlgilenir misiniz?
> [İmza] · İstemiyorsanız yanıtlamanız yeterli.

## 3. CXGözlem

- **ICP:** Genesys Cloud (sonra Amazon Connect/NICE CXone) kullanan veya geçiş yapan 50–2.000 ajanlı kurumlar ve BPO'lar.
- **Sektörler:** BPO, telekom, e-ticaret, bankacılık, havayolu, enerji.
- **Unvanlar:** CC Teknoloji Müdürü, Genesys Platform Sahibi, NOC/Operasyon Müdürü, BPO Teknoloji Direktörü.
- **Apollo:** Teknoloji = Genesys Cloud / Amazon Connect; Türkiye; 200+ çalışan.
- **Sales Navigator:** Keyword "Genesys Cloud"; Title "Contact Center", "Platform", "Telephony".
- **Apify sorguları:** LinkedIn iş ilanlarında "Genesys Cloud" + Türkiye; Genesys AppFoundry'de Türkiye'den yayıncılar; Genesys Türkiye Partner Day katılımcı firmaları.
- **Sinyaller:** Genesys Cloud admin ilanı, Avaya'dan geçiş duyurusu, uzaktan ajan modeline geçiş.
- **Kanallar:** Genesys iş ortakları (yeniden satış/referans), AppFoundry (global).
- **Döngü:** 1–3 ay. **Demo:** Deneme org'unda canlı olay akışı; müşterinin kendi org'una salt-okunur OAuth ile 1 günlük analiz. **Pilot:** 30 gün, tek kuyruk grubu.

**Cold email:**
> Konu: Genesys Cloud'da düşen çağrıların kaynağı
>
> Merhaba [Ad], bulut contact center'da bir çağrı düştüğünde sorunun ajan ağı mı, operatör mü, platform mu, IVR akışı mı olduğunu ayırmak çoğu zaman saatler alıyor.
> CXGözlem Genesys Cloud olaylarını ve kalite metriklerini birleştirip her kesintiyi kaynağına göre sınıflandırır, gerekirse ServiceNow/Jira kaydı açar.
> Salt-okunur bir bağlantıyla son 7 günün düşen çağrı analizini ücretsiz çıkarabiliriz. Kısa bir demo uygun olur mu?
> [İmza] · İstemiyorsanız yanıtlamanız yeterli.

## 4. SIPKopilot

- **ICP:** VoIP operatörleri, bulut santral sağlayıcıları, PBX entegratörleri/MSP'ler, voice AI şirketlerinin telefon ekipleri (global).
- **Büyüklük:** 5–500 çalışan.
- **Unvanlar:** VoIP/NOC Mühendislik Müdürü, Teknik Destek Müdürü, CTO, Telephony Engineer.
- **Apollo:** Industry Telecommunications; Keywords "SIP", "VoIP", "Asterisk", "Kamailio", "FreeSWITCH", "SBC"; Global + Türkiye.
- **Sales Navigator:** Title "VoIP Engineer", "Telephony", "NOC"; Company keywords "UCaaS", "SIP trunk".
- **Apify sorguları:** GitHub kullanıcıları/organizasyonları Kamailio/FreeSWITCH/Asterisk projelerine katkı veren şirketler; YC "Telecommunications" ve "Conversational AI" dizinleri; iş ilanlarında "PCAP" + "SIP".
- **Kanallar:** Ürün odaklı büyüme (ücretsiz katman), r/VOIP ve Kamailio/Asterisk topluluklarında içerik, Hacker News "Show HN", YouTube SIP hata ayıklama içerikleri, Türkiye'de doğrudan satış.
- **Döngü:** Günler (self-servis) – 1 ay (sağlayıcı planı). **Demo:** Herkese açık örnek pcap'lerle canlı analiz. **Pilot:** 14 gün Ekip planı.

**Cold email:**
> Konu: Tek yönlü ses arızası için 30 saniyelik teşhis
>
> Merhaba [Ad], SIP arızalarında pcap toplamak kolay, okumak zaman alıyor; çoğu zaman seviye-3 mühendis gerekiyor.
> SIPKopilot pcap'i yüklediğiniz anda çağrı akışını çizer, NAT, codec uyuşmazlığı, 4xx/5xx ve RTP kaybı gibi nedenleri açıklar ve çözüm önerir. Numaralar ve IP'ler yüklemede maskelenir.
> Ekibiniz için 14 günlük ücretsiz erişim açabilirim; zor bir pcap'iniz varsa birlikte bakalım mı?
> [İmza] · İstemiyorsanız yanıtlamanız yeterli.

## 5. AjanSınav

- **ICP:** Türkçe voice AI geliştiren/satan şirketler; voice bot dağıtan büyük CC'ler; sonra global voice AI ajansları.
- **Unvanlar:** CTO, Head of AI, Konuşma Tasarımı Lideri, CC Dijital Dönüşüm Müdürü, QA Lideri.
- **Apollo:** Keywords "voice AI", "sesli asistan", "konuşmalı yapay zeka", "conversational AI"; Türkiye; 10+ çalışan.
- **Sales Navigator:** Title "Conversational AI", "Konuşmalı", "Voice"; Industry Software, Banking, Telecom.
- **Apify sorguları:** Webrazzi/Egirisim'de "sesli asistan" girişim haberleri; LinkedIn ilanlarında "voice bot" + Türkiye; Product Hunt "voice agent" lansmanları (global).
- **Sinyaller:** Voice bot lansman haberi, "konuşma tasarımcısı" ilanı, voice AI ihalesi.
- **Kanallar:** Voice AI sağlayıcılarıyla ortaklık (müşterilerine kalite raporu), Vapi/Retell/LiveKit topluluk entegrasyonları.
- **Döngü:** 2–6 hafta. **Demo:** Müşterinin test numarasındaki ajana 20 Türkçe senaryo + rapor. **Pilot:** 30 gün, 500 test dakikası dahil.

**Cold email:**
> Konu: Sesli asistanınızı her güncellemede kaç kez arıyorsunuz?
>
> Merhaba [Ad], voice agent'lar çoğu zaman elle aranarak test ediliyor; aksan, gürültü ve söz kesme senaryoları ancak canlıda ortaya çıkıyor.
> AjanSınav asistanınızı gerçek telefon hattından Türkçe müşteri personalarıyla arar, görev başarısını, yanlış bilgiyi ve gecikmeyi puanlar; her yayından önce otomatik çalışır.
> Test numaranıza 20 senaryoluk ücretsiz bir koşu yapıp raporu paylaşabilirim. Uygun olur mu?
> [İmza] · İstemiyorsanız yanıtlamanız yeterli.
