# Teknik Mimari ve MVP Planları (En İyi 5)

Genel ilke: **Vercel yalnızca web arayüzü ve kısa ömürlü API için** kullanılır. SIP/RTP dinleme, test çağrısı başlatma, uzun süren iş kuyrukları ve on-prem veri toplama Vercel'de çalıştırılmaz; bunlar Docker konteynerlerinde (müşteride veya bir VPS/Kubernetes'te) çalışır.

## Ortak platform

| Katman | Seçim | Gerekçe |
|---|---|---|
| Frontend | Next.js + TypeScript (Vercel) | Hızlı geliştirme, SSR, kolay deploy |
| API | FastAPI (Python) veya Next.js Route Handlers | Telekom ayrıştırma kütüphaneleri Python'da güçlü (pyshark, scapy) |
| Veritabanı | PostgreSQL (Supabase veya kendi barındırılan) + Row Level Security | Çok kiracılı izolasyon |
| Kuyruk/önbellek | Redis (+ RQ/Celery) | Zamanlanmış testler, mutabakat işleri |
| Gözlemlenebilirlik | OpenTelemetry → Prometheus/Grafana | Kendi ürünümüzü izlemek |
| AI | Anthropic veya OpenAI API (yalnızca maskelenmiş metadata), opsiyonel yerel model | KVKK: ses/kişisel veri yurt dışına çıkmamalı |
| İş akışı | n8n (uyarı yönlendirme, ITSM) | Kod yazmadan entegrasyon |
| Veri toplama | Apify yalnızca pazar araştırması/lead için; ürün verisi müşteri sistemlerinden | — |
| Kimlik | Supabase Auth / SSO (SAML/OIDC kurumsal planda) | Kurumsal gereksinim |
| Dağıtım | Docker; kurumsal müşteride on-prem "toplayıcı ajan" | Bankalar için veri müşteride kalır |

Çok kiracılık: her tabloda `tenant_id`, PostgreSQL RLS, kiracı başı şifreleme anahtarı (kurumsal planda). Güvenlik: TLS her yerde, ajan → bulut yalnızca giden HTTPS, salt-okunur DB kullanıcıları, denetim kaydı (audit log), gizli anahtarlar kasada (ör. Doppler/Vault), yıllık sızma testi.

---

## 1. KayıtGüvence

```
[Santral CDR: Avaya CDR/CMS, Cisco CDR, Genesys API] ─┐
                                                       ├─► Toplayıcı Ajan (Docker, müşteride) ─► Mutabakat motoru (Python)
[Kayıt DB: Verint/NICE/yerli, salt-okunur SQL] ────────┘          │                                   │
[Ses dosyaları (opsiyonel, örnekleme)] ─► ffmpeg RMS/kanal analizi ┘                                   ▼
                                                                              Sonuç özeti (kişisel veri yok) ─► Bulut panel (Next.js)
```
- **Veri toplama:** Müşteride çalışan ajan; CDR dosyalarını SFTP/dizinden okur, kayıt DB'sine salt-okunur bağlanır (SQL Server/Oracle/PostgreSQL). Genesys Cloud için API.
- **Eşleştirme:** Çağrı kimliği yoksa (sık durum) dahili + zaman penceresi + süre toleransı ile bulanık eşleştirme; transfer bacakları için çağrı zinciri modeli.
- **Ses kontrolü:** Örnekleme ile kanal başı RMS, sessizlik oranı, süre tutarlılığı; kişisel veri içeren ses **buluta gönderilmez**.
- **Bulut:** Yalnızca sayısal özet ve maskelenmiş çağrı kimlikleri. Kurumsal (banka) planında panel de on-prem.
- **Agent gereksinimi:** Evet. **Cloud/on-prem:** Hibrit, bankalar için tam on-prem seçeneği.
- **KVKK:** Veri işleyen sıfatı; veri işleme sözleşmesi; ses verisi yerinde işlenir.

## 2. HatNabzı

```
Zamanlayıcı (Redis) ─► Çağrı işçisi (Asterisk/ARI veya SIPp + baresip, VPS) ─► Operatör SIP trunk ─► Müşterinin 0850/444 hattı
                                    │ kayıt (RTP→WAV)
                                    ▼
                    Analiz: anons ses parmak izi, STT (Whisper, yerel), DTMF adımı, MOS tahmini, ölü hava
                                    ▼
                    PostgreSQL ─► Next.js panel (Vercel) ─► Uyarı (SMS/Teams/Slack/e-posta)
```
- Çağrı işçileri Türkiye'de bir VPS'te (yerel operatör trunk'ı ve gecikme için).
- STT kendi sunucumuzda (Whisper/faster-whisper) → ses yurt dışına çıkmaz.
- Agent gereksinimi yok (entegrasyonsuz). Çok kiracılı SaaS.

## 3. CXGözlem

```
Genesys Cloud Notifications (WebSocket) + Analytics API ─► Toplayıcı (Python, konteyner) ─► Olay deposu (PostgreSQL/Timescale)
Ajan masaüstü ölçüm ajanı (opsiyonel; ping/jitter/CPU) ───────────────────────────────┘          │
                                                                                     Sınıflandırma kuralları + LLM özet
                                                                                                  ▼
                                                                         Next.js panel + ServiceNow/Jira (n8n)
```
- Uzun ömürlü WebSocket aboneliği Vercel'de değil, konteynerde.
- API limitlerine uygun hız sınırlama ve geri basınç.
- Agent: masaüstü ölçüm ajanı opsiyonel.

## 4. SIPKopilot

```
Pcap yükleme (tarayıcı) ─► Nesne depolama (şifreli, 7 gün sonra otomatik silme)
                         ─► Ayrıştırma işçisi (tshark/pyshark, konteyner) ─► Maskeleme (numara/IP) ─► Diyalog modeli
                         ─► Kural motoru (deterministik) + LLM açıklama (maskeli metadata) ─► Ladder diyagramı + rapor
HEP alıcı (UDP 9060, konteyner) ─► aynı boru hattı (Ekip/API planı)
```
- Kural motoru önce: LLM yalnızca açıklama ve öneri yazar; teşhis deterministik kurala dayanır (halüsinasyon riskini azaltır).
- Agent yok (yükleme) / HEP için müşterinin SBC/proxy'sinden yönlendirme.

## 5. AjanSınav

```
Senaryo (YAML/UI) ─► Orkestratör (Python) ─► Persona: LLM metin + TTS ─► SIP/PSTN çağrı (Asterisk/LiveKit SIP) ─► Hedef voice agent
                                  ▲                                      │ kayıt
                                  └──── STT ◄─────────────────────────────┘
                         Değerlendirici (LLM rubrik + gecikme ölçümü) ─► Rapor / CI sonucu (GitHub Action)
```
- Gerçek zamanlı ses döngüsü konteynerde; Vercel yalnızca UI.
- Gecikme ölçümü: karşı tarafın konuşma bitişi → ajan sesinin başlangıcı (VAD ile).
- Maliyet kontrolü: test başı dakika sınırı, önbelleğe alınmış TTS.

---

## Tahmini aylık altyapı maliyeti (ilk 10 müşteri)

| Ürün | Altyapı | Değişken |
|---|---|---|
| KayıtGüvence | 100–200 $ (panel + DB) | Neredeyse sıfır (veri müşteride) |
| HatNabzı | 100–250 $ (VPS + DB + STT GPU'suz) | Test dakikaları (operatör tarifesi; numara başı aylık test sayısı fiyatlamaya dahil) |
| CXGözlem | 150–300 $ | Az |
| SIPKopilot | 50–150 $ | LLM (rapor başı ~0,01–0,05 $, tahmini) |
| AjanSınav | 150–300 $ | Dakika + STT + TTS + LLM (test dakikası başı tahmini 0,05–0,12 $) |

Değişken maliyet rakamları tahmindir; sağlayıcı tarifeleriyle doğrulanmalıdır.
