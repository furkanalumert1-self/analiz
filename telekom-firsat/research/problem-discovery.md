# Aşama 2 — Problem Keşfi

Araştırma tarihi: 2026-11-30 · Kaynaklar: Reddit (392 gönderi, Apify `automation-lab/reddit-scraper`), G2 (120 yorum: Cyara, Genesys Cloud CX, NICE CXone, Avaya Experience Platform; Apify `zen-studio/g2-reviews-scraper`), web araması, üretici dokümanları.

> Kanıt notu: Reddit ve G2 verisi niteliksel sinyaldir; istatistiksel temsil iddiası taşımaz. Ham veri `research/private/raw/` altında (git dışı).

## Özet tablo

| # | Problem | Kim yaşıyor | Bugünkü çözüm | Bağımsız kanıt sayısı | Güven |
|---|---|---|---|---|---|
| P1 | Eksik / sessiz / tek yönlü çağrı kaydı fark edilmiyor | Düzenlemeye tabi contact center'lar | Manuel örnekleme, SQL sorguları, şikâyet sonrası inceleme | 5 (Verint ×2, Kerv, NICE, Uniphore, VoIPmonitor dokümanı) | Yüksek (global) / Orta (TR) |
| P2 | IVR/numara arızası müşteri şikâyetiyle öğreniliyor; IVR değişikliği elle test ediliyor | 444/0850 hattı olan her kurum | Ekip telefonla arıyor | 4 (Cyara, Spearline, Klearcom, Reddit r/VOIP) | Yüksek |
| P3 | Bulut CC'de çağrı düşmesi ve kalite sorununun kaynağı ayrıştırılamıyor; raporlar katı | Genesys/NICE kullanıcıları | Destek kaydı, Power BI, API | G2: NICE'ta 5+ "çağrı düşüyor" yorumu; Genesys'te 6+ raporlama/Power BI şikâyeti | Yüksek |
| P4 | SIP hata ayıklaması uzmanlık ve zaman istiyor | VoIP operatörleri, MSP'ler, voice AI şirketleri | sngrep, Wireshark, Homer | Reddit (tek yönlü ses başlıkları), Retell iş ilanı, sngrep/Homer yaygınlığı | Orta |
| P5 | Voice AI ajanları elle aranarak test ediliyor; üretimde gecikme/yanlış cevap | Voice AI ekipleri | Elle arama, ev yapımı araçlar | Reddit (≥5 başlık), 4+ fonlanmış YC girişimi | Yüksek (global) |
| P6 | Contact center platformlarının raporlama/toplu yönetimi yetersiz | Genesys yöneticileri | API scriptleri, BI araçları | G2 Genesys yorumları | Orta-Yüksek |
| P7 | Ele geçirilen santrallerden kaçak uluslararası arama | KOBİ, oteller | Fatura gelince fark ediliyor | Check Point raporu (1.200+ kuruluş, 2020), CFCA tahminleri; **TR vakası bulunamadı** | Düşük (TR) |
| P8 | Telekom sözleşmesi/fatura israfı | Orta ölçekli kurumlar | Excel | Reddit (80 bin $ kilitli SIP sözleşmesi), Expensify (%12'ye kadar hatalı fatura iddiası) | Düşük-Orta |
| P9 | Avaya'dan buluta konfigürasyon taşıma otomatik değil | Avaya müşterileri | Danışmanlık + elle | Genesys topluluğu "otomatik araç yok"; Avaya Aura 10.1 destek sonu duyurusu | Orta |
| P10 | Kayıtların AI/analitikte kullanımı KVKK riski | Ses analitiği yapan kurumlar | Erişim kısıtı, maskeleme | KVKK 2020/504 (maskeleme), 2022/224, 2023/1548 kararları | Orta |

## Ayrıntılar ve kaynaklar

### P1 — Kayıt bütünlüğü
- Verint: "Kayıt platformu yalnızca aldığını raporlayabilir"; switch ile kaydı eşleştirip boşluğu gerçek zamanlı uyaran ürünü var — [Capture Verification](https://verint.com/financial-compliance/automated-verification), [The Compliance Gap Your Call Recorder Can't See](https://www.verint.com/blog/compliance-gap-your-call-recorder-cant-see/), [The Silent Threat](https://www.verint.com/blog/the-silent-threat/).
- Kerv CDR Assure: CDR ile kayıt metadata'sını gerçek zamanlıya yakın karşılaştırıyor — [kerv.com](https://kerv.com/?p=51964).
- Uniphore: firewall değişikliğinde RTP kaybolunca sessiz kayıt oluşması örneği — [U-Capture Quality of Recording](https://www.uniphore.com/wp-content/uploads/2023/05/U-Capture_Quality_of_Recording.pdf).
- VoIPmonitor: bir yönde >%95 sessizlik tek yönlü ses göstergesi — [Silence detection](https://www.voipmonitor.org/doc/Silence_detection).
- Sektör yazısı: "En yaygın hata, kurulumdan sonra kayıt sisteminin çalıştığının varsayılması" — [No Jitter](https://www.nojitter.com/contact-centers/call-center-monitoring-matters).
- **Türkiye boşluğu:** Bu ürünler yalnızca kendi kayıt sistemleri için çalışıyor (Verint/NICE eklentisi). Çok üreticili, bağımsız denetim yapan yerli ürün bulunamadı. Girişimcinin Verint/Avaya/SQL Server deneyimi bu işin tam merkezinde.

### P2 — IVR / numara arızaları
- Cyara Pulse: belirli aralıklarla sentetik çağrı — [cyara.com](https://cyara.com/lp/cyara-ivr-testing-monitoring-automation/).
- Klearcom: ölü hava ve tek yönlü sesi sentetik çağrıyla müşteriden önce yakalama — [blog](https://blog.klearcom.com/dead-air-phone-call-troubleshooting); AWS'de 12 aylık 90.000 $ liste fiyatı — [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-62qukfolxduea).
- G2 (Cyara): "Çağrı akışı sık değişince testleri sürdürmek sabır ister", "öğrenme eğrisi dik, maliyet yüksek", "numaraları düzeltmek operatörle haftalarca e-posta aldı".
- Reddit r/VOIP: "Büyük bir CC işletirken release döngüsünden (test) bıktım, SaaS yaptım" ve "Asterisk IVR'larını nasıl test ediyorsunuz?" başlıkları.

### P3 — Bulut CC gözlemlenebilirliği
- G2 NICE CXone: "çağrılar rastgele düşüyor, diğer ajanlarda da oluyor, ağ sorunu değil", "VDI ile iyi çalışmıyor", "yavaş internette kullanılamıyor".
- G2 Genesys Cloud: "rapor/dashboard özelleştirme Power BI, Tableau veya Analytics API'ye bağımlı", "toplu düzenleme API olmadan zor", "bir özelliğin neden kullanılamadığı belirsiz".
- Operata bu boşluğu "CX Observability" kategorisi olarak tanımlıyor; GetApp başlangıç fiyatı 3.000 (birimi belirtilmemiş) — [CX Today](https://www.cxtoday.com/?p=108479), [GetApp](https://www.getapp.com/it-communications-software/a/operata/).

### P4 — SIP hata ayıklama
- Reddit: "Weird, intermittent one-way audio on a SIP soft phone" (r/sysadmin), "One way audio" (r/ciscoUC, CUBE–CUCM akışı), "Can't answer calls or one way audio" (r/VOIP).
- Retell AI iş ilanı: çağrı hatalarını PCAP, SIP trace ve operatör loglarıyla ayıklayacak telefon mühendisi — [YC jobs](https://www.ycombinator.com/companies/retell-ai/jobs/b03bugG-telephony-voip-engineer-remote).
- Microsoft: INVITE reddi veya SBC eşleşme sorunlarında Call Analytics yardımcı olmuyor, SBC loglarına bakmak gerekiyor — [Microsoft Learn](https://learn.microsoft.com/en-us/training/modules/monitor-troubleshoot-teams-phone-system/6-diagnose-troubleshoot-direct-routing-issues).

### P5 — Voice AI testi
- Reddit r/VoiceAutomationAI: "Haftada 40 kez kendi voice agent'ımı aramaktan yoruldum, kendi test aracımı yaptım"; "Tüm voice agent test araçlarını karşılaştırdım (Hamming, Bluejay, Cekura...)"; "Gerçek dünya koşullarında (gürültü, kötü mikrofon) nasıl test ediyorsunuz?".
- r/AIVoice_Agents: "500+ çağrıdan sonra neler ters gitti"; r/AI_Agents: "Asıl korkutucu hata, kendinden emin yanlış cevap".
- Pazar: Coval 28 M$ Seri A — [TNW](https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing); Cekura 30 $/koltuk, 0,25 $/test dakikası — [Cekura pricing](https://www.cekura.ai/pricing).

### P7 — Toll fraud
- Check Point: Sangoma/Asterisk santrallerine saldırılar, 60 ülkede 1.200+ kuruluş — [blog](https://blog.checkpoint.com/security/whos-calling-gaza-and-west-bank-hackers-exploit-and-monetize-corporate-voip-phone-system-vulnerability-internationally/). Türkiye hedef listede yok; Türkiye'ye özgü güncel vaka bulunamadı → talep doğrulanmalı.

### P8 — Telekom israfı
- Reddit r/VOIP: "İhtiyacımız olmayan 80 bin $'lık SIP/PRI sözleşmesine kilitlendik".
- r/MicrosoftTeams (2026-11-30): "60 kullanıcının calling plan'ları M365 faturasının geri kalanından pahalı; Direct Routing değer mi?" → Direct Routing'e geçiş + izleme ihtiyacı sinyali.

## Teknik ekiplerin "görünmeyen" işleri (Excel/SQL/log ile yürüyen süreçler)
1. Günlük "dünkü çağrıların hepsi kaydedildi mi?" SQL kontrolü (P1).
2. IVR yayın sonrası elle arama testi (P2).
3. Operatör arızasında pcap toplayıp e-postayla gönderme (P4).
4. Genesys/Avaya'dan saatlik çağrı raporu için Excel birleştirme (P6; Reddit r/workforcemanagement "metrics genesys cloud").
5. Dahili açma/kapama ve lisans takibi (Kurmi'nin çözdüğü iş).
6. Telekom faturalarının Excel'de kontrolü (P8).
