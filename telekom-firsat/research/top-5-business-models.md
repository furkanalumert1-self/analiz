# En İyi 5 Fırsat — Detaylı İş Modeli

Seçim: ağırlıklı puanı en yüksek 5 fırsat. 5. sırada AjanSınav ile GenesysKit eşit (75,0); AjanSınav, Türkiye dışına ölçeklenme ve lead bulma kolaylığı nedeniyle seçildi, GenesysKit ise CXGözlem'in eklenti modülü olarak ele alındı.

| # | Ürün | Puan | Kanıt | İlk müşteri tahmini |
|---|---|---:|---|---|
| 1 | KayıtGüvence | 81,0 | Orta | 60–90 gün (güvenlik incelemesi) |
| 2 | HatNabzı | 77,0 | Orta | 30–45 gün |
| 3 | CXGözlem | 77,0 | Orta | 60–90 gün |
| 4 | SIPKopilot | 77,0 | Orta | 30 gün (self-servis, düşük tutar) |
| 5 | AjanSınav | 75,0 | Orta | 30–60 gün |

Teknik mimari ayrıntıları: [technical-architecture.md](technical-architecture.md) · Fiyat ve gelir: [pricing-strategy.md](pricing-strategy.md) · Satış: [sales-strategy.md](sales-strategy.md).

---

## 1. KayıtGüvence — Çok Üreticili Kayıt Bütünlüğü Denetçisi

**Ne yapar?** Santral/CCaaS çağrı kayıtlarını (CDR) kayıt sisteminin veritabanıyla her gün (sonra neredeyse gerçek zamanlı) eşleştirir. Kaydı olmayan çağrıyı, süresi tutmayan kaydı, sessiz veya tek kanallı kaydı, açılamayan dosyayı, saklama süresi dolmuş ama silinmemiş kaydı tespit eder; uyum ekibine imzalı rapor üretir.

**Çözdüğü problem:** Kayıt sistemi yalnızca aldığı çağrıyı bilir. Eksik kayıt, şikâyet ya da denetim sırasında ortaya çıkar. Bugün bu kontrol manuel SQL, örnekleme veya hiç yapılmaz (bkz. [problem-discovery.md](problem-discovery.md) P1).

**Müşteri neden öder?** (1) Denetimde eksik kayıt bulunması itibar ve idari yaptırım riski taşır, (2) BPO'lar müşteri sözleşmelerinde kayıt oranı SLA'sı taahhüt eder, (3) mühendislik ekibinin günlük manuel kontrol yükü kalkar.

**Farklılaşma:** Verint/NICE/Kerv çözümleri kendi ekosistemleri içindir ve kurumsal fiyatlıdır. KayıtGüvence **üreticiden bağımsızdır** (Avaya + Verint, Genesys + NICE, Cisco + yerli kayıt) ve KVKK saklama/imha raporunu da üretir.

**Türkiye uyarlaması:** KVKK saklama-imha politikası raporu, Türkçe arayüz, on-prem/TR veri merkezi kurulum seçeneği (bankalar için zorunluya yakın), TL faturalama.

**Uluslararası ayrışma:** Orta ölçekli (100–1.000 koltuk) müşteriye, kurulumu günler içinde biten, koltuk başı şeffaf fiyat.

**İş modeli:** Kurulum ücreti + koltuk başı aylık abonelik; yıllık sözleşme. Entegratörlere (ör. Avaya/Genesys iş ortakları) %20–30 kanal marjı.

**MVP (ilk versiyon):**
- Konnektörler: Avaya CDR (dosya/SFTP), Genesys Cloud Conversations API, Verint/NICE/genel kayıt DB (salt-okunur SQL Server görünümü)
- Günlük mutabakat raporu (eksik, süre farkı > X sn, kayıt-sız transfer bacakları)
- Ses dosyası örnekleme ile sessizlik/tek kanal tespiti (ffmpeg + RMS)
- E-posta/Teams uyarısı, CSV/PDF rapor

**Sonraki versiyonlar:** Gerçek zamanlıya yakın akış, Cisco/NICE CXone konnektörleri, KVKK imha iş akışı, kök neden önerisi (AI), çok kiracılı BPO paneli.

**7 günlük demo:** Sentetik CDR + kayıt veritabanı (SQL Server) üret; eşleştirme motoru; Next.js rapor ekranı; "dün 14.233 çağrının 37'si kayıtsız" demo senaryosu.
**30 günlük MVP:** 2 konnektör, on-prem ajan (Docker), günlük rapor, 1 pilot müşteri (ücretsiz/indirimli, 30 gün).
**60 günlük ticari ürün:** 4 konnektör, sessizlik analizi, rol bazlı erişim, denetim kaydı, sözleşme/KVKK dokümantasyonu, ilk ücretli müşteri.

**Tahmini geliştirme maliyeti:** Kurucunun zamanı dışında ~1.500–3.000 $ (test ortamı, pentest öncesi tarama, alan adı, hukuk danışmanlığı ön görüşme). Üçüncü taraf: bulut (~50–150 $/ay), e-posta (~20 $/ay). **Teknik bağımlılıklar:** Müşterinin CDR ve kayıt DB'sine salt-okunur erişim; ses dosyasına erişim (opsiyonel).

**Riskler ve karşıt kanıtlar:** Bankalarda satış ve güvenlik incelemesi uzun; Türkiye'de talebin büyüklüğü doğrudan doğrulanmadı (global ürünler var ama TR'de bu sorunu açıkça dile getiren kaynak bulunamadı). Doğrulanması gereken varsayım: "Kurumların en az %X'inde aylık kayıt kaybı oranı fark edilecek düzeyde (>%0,5)".

---

## 2. HatNabzı — 0850/444 Numara ve IVR Sentetik İzleme

**Ne yapar?** Müşterinin müşteri hizmetleri numaralarını belirlenen sıklıkta (ör. 5–15 dk) gerçek telefon hattından arar; bağlantı, karşılama anonsu, IVR menü adımları (DTMF + konuşma tanıma), bekleme süresi, ses kalitesi ve ölü havayı ölçer. Sapmada SMS/Teams/Slack uyarısı verir; IVR değişikliği sonrası regresyon testi çalıştırır.

**Problem:** Arızalar müşteri şikâyetiyle öğrenilir; IVR yayınları elle aranarak test edilir.

**Neden öder?** Kapalı bir 444 hattı satış/itibar kaybıdır; sentetik izleme ilk dakikada haber verir. Entegrasyon gerektirmez → güvenlik incelemesi minimum.

**Farklılaşma:** Cyara/Spearline/Klearcom kurumsal fiyatlı (Klearcom AWS listesi 90.000 $/yıl). HatNabzı numara başı fiyat, Türkçe IVR anlama, yerel operatör hatları.

**MVP:** Asterisk/SIPp tabanlı çağrı motoru, numara başı zamanlanmış test, anons ses parmak izi karşılaştırması, Whisper/Türkçe STT ile menü metni doğrulama, uptime panosu, uyarılar.
**Sonra:** Görsel IVR senaryo editörü, yük testi, çok operatörlü test (Turkcell/Vodafone/TT hatlarından), uluslararası test noktaları.

**7 gün:** 1 numarayı 15 dk'da bir arayan, anonsu kaydedip benzerlik skoru çıkaran ve panoda gösteren demo; potansiyel müşterinin **kendi numarası için ücretsiz 7 günlük rapor** üretmek mümkün (müşterinin yazılı izniyle).
**30 gün:** 10 numara, IVR adım senaryosu, uyarılar, 3 pilot.
**60 gün:** Ödeme, çok kiracılı panel, aylık SLA raporu.

**Maliyet:** VPS (2–4 vCPU, ~30–60 $/ay), SIP trunk ve dakika ücreti (operatör tarifesine göre; 0850/444 aramaları ücretli → test sıklığı fiyata dahil edilmeli), STT (kendi barındırılan Whisper veya API).
**Riskler:** Dakika maliyeti marjı eritebilir; otomatik arama trafiğinin operatör kullanım koşullarına uygunluğu ve hukuki teyidi gerekir (bkz. [regulatory-analysis.md](regulatory-analysis.md)).

---

## 3. CXGözlem — Bulut Contact Center Gözlemlenebilirlik

**Ne yapar?** Genesys Cloud (sonra Amazon Connect, NICE CXone) olay akışlarını, çağrı kalite metriklerini (MOS, jitter, kesinti nedeni), ajan durumlarını ve opsiyonel ajan bilgisayarı ağ ölçümlerini birleştirir; "çağrı düştü" olayını ajan ağı / operatör / platform / IVR akışı olarak sınıflandırır, ServiceNow/Jira'da olay açar. Modül olarak GenesysKit (toplu yönetim, konfigürasyon yedeği, saatlik raporlar) eklenir.

**Problem:** G2'de NICE ve Genesys kullanıcıları çağrı düşmesi, VDI sorunları ve katı raporlamadan şikâyetçi.
**Neden öder?** Ajan başı maliyetle kıyaslandığında küçük bir bedelle, düşen çağrı ve arıza çözüm süresi (MTTR) azalır.
**Farklılaşma:** Operata/IR/Nectar kurumsal ve yabancı; CXGözlem Türkçe, TL, yerel destekli ve Avaya'dan Genesys'e geçen müşterilerin geçiş dönemine özel (hibrit görünüm).

**MVP:** Genesys Cloud OAuth (client credentials), Notifications API WebSocket aboneliği, Analytics conversation details, çağrı sonlanma nedeni sınıflandırması, olay zaman çizelgesi, uyarılar.
**7 gün:** Genesys Cloud deneme org'u ile canlı olay akışı panosu. **30 gün:** Sınıflandırma kuralları, ITSM entegrasyonu, 1 pilot. **60 gün:** Ajan masaüstü ölçüm ajanı (Electron/Go), GenesysKit toplu düzenleme, ücretli müşteri.
**Riskler:** Türkiye'de Genesys Cloud müşteri sayısı doğrulanmadı; Genesys'in yerleşik araçları gelişebilir; AppFoundry ortaklık süreci zaman alır.

---

## 4. SIPKopilot — PCAP/HEP için AI Destekli SIP Arıza Analizi

**Ne yapar?** Pcap/pcapng yüklenir (veya HEP akışı gönderilir). SIP diyalogları ve RTP akışları çıkarılır, ladder diyagramı çizilir, kural motoru + LLM ile kök neden açıklanır: "SDP'deki c= özel IP (NAT), RTP tek yönlü → SBC'de media latching açın" gibi. Numara/IP maskeleme yükleme anında yapılır.

**Problem:** SIP hata ayıklama uzmanlık ister; açık kaynak araçlar veriyi gösterir, yorumlamaz.
**Neden öder?** Destek ekibinin arıza başına harcadığı saatleri azaltır; seviye-1 destek ekibi seviye-3 bilgisine erişir.
**Farklılaşma:** Homer/sngrep/VoIPmonitor görselleştirir; SIPKopilot açıklar ve önerir. Self-servis, global satılabilir (İngilizce/Türkçe).

**MVP:** Pcap yükleme → tshark/pyshark ile ayrıştırma → diyalog modeli → 40–60 deterministik kural (4xx/5xx kodları, SDP codec uyuşmazlığı, NAT, RTP yokluğu, re-INVITE döngüsü, timer B/F) → LLM ile açıklama (yalnızca maskelenmiş metadata gönderilir).
**7 gün:** Pcap yükle → ladder + 15 kural + açıklama. **30 gün:** Ekip çalışma alanı, paylaşılabilir rapor linki, ücretsiz/ücretli katman. **60 gün:** HEP alıcı, Homer API, Slack botu, API.
**Riskler:** Düşük kişi başı gelir → çok sayıda müşteri gerekir; açık kaynak alışkanlığı; pcap'ler kişisel veri içerebilir.

---

## 5. AjanSınav — Türkçe Voice AI Ajanları için Telefon Üzerinden Test ve İzleme

**Ne yapar?** Gerçek telefon hattından voice AI ajanını arayan, LLM ile "müşteri personası" (aksan, gürültü, söz kesme, yanlış bilgi verme) canlandıran, konuşmayı puanlayan (görev tamamlandı mı, yanlış bilgi, gecikme, kesinti) test platformu; üretimdeki çağrı kayıtlarını/transkriptlerini izleyip regresyon uyarısı verir.

**Problem:** Geliştiriciler ajanı elle arıyor; Türkçe ve yerel telefon koşullarına odaklı araç yok.
**Neden öder?** Bankalara/e-ticarete voice bot satan sağlayıcı, her yayında kalite kanıtı sunmak zorunda; hatalı bot itibar riski.
**Farklılaşma:** Hamming/Cekura/Coval İngilizce ağırlıklı ve iyi fonlanmış. AjanSınav: Türkçe persona kütüphanesi, Türk PSTN üzerinden test, KVKK uyumlu veri yerleşimi; sonra Orta Doğu/Orta Asya dillerine genişleme.

**MVP:** Senaryo tanımı (YAML/UI), Asterisk/LiveKit ile arama, TTS persona, STT transkript, LLM değerlendirici (rubrik), gecikme ölçümü (turn latency), rapor.
**7 gün:** 1 ajana 10 senaryo çalıştıran CLI + rapor. **30 gün:** Web UI, CI tetiklemesi (GitHub Action), 3 pilot (Türk voice AI sağlayıcıları). **60 gün:** Üretim izleme (webhook ile transkript alma), ödeme.
**Riskler:** Global rakipler Türkçe desteği ekleyebilir; Türk voice AI pazarı genç; değişken maliyet yüksek (telefon + STT + TTS + LLM).
