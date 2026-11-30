# Regülasyon ve Risk Analizi (Türkiye)

> Bu bölüm bilgilendirme amaçlıdır, hukuki görüş değildir. ⚖️ işaretli konular için bir bilişim/KVKK avukatından yazılı görüş alınmalıdır. Kaynaklar 2026-11-30 tarihinde kontrol edilmiştir.

## 1. Ürün türüne göre regülasyon yükü

| Tür | Örnek (bu rapordan) | BTK yetkilendirmesi | KVKK yükü | Genel risk |
|---|---|---|---|---|
| **Telekomünikasyon hizmeti sunan** (numara tahsisi, üçüncü kişilere ses taşıma) | AgentPhone benzeri "AI ajanına numara" | Gerekli olabilir ⚖️ (5809 s. Elektronik Haberleşme Kanunu; BTK yetkilendirme) | Yüksek | **Kaçınılmalı** |
| **Mevcut altyapıya yazılım sağlayan** | CXGözlem, GenesysKit, GeçişHaritası, DahiliYönet | Gerekmez (hizmet sunan müşteridir) — teyit ⚖️ | Orta (veri işleyen) | Düşük |
| **Yalnızca metadata analiz eden** | KayıtGüvence (temel), SIPKopilot, KaçakKalkan, RotaKalite | Gerekmez | Orta: CDR'daki telefon numaraları kişisel veridir | Düşük-Orta |
| **Ses verisi işleyen** | KayıtGüvence (ses kontrolü), AjanSınav (üretim izleme), SesMaske, Auto-QA | Gerekmez | Yüksek: ses kaydı kişisel veri; biyometrik amaçla kullanılırsa özel nitelikli | Orta-Yüksek |
| **Kendi adına test çağrısı başlatan** | HatNabzı, AjanSınav (test) | Lisanslı operatörden abone olarak hat almak yeterli görünüyor ⚖️ | Düşük (IVR anonsu kişisel veri değil; canlı temsilciye bağlanırsa temsilci sesi kişisel veri) | Orta |

**Sonuç:** Öncelik verilen 5 ürünün hiçbiri elektronik haberleşme hizmeti sunmaz; regülasyon yükü ağırlıkla KVKK ve müşteri sektörünün (bankacılık) dış hizmet kurallarıdır.

## 2. KVKK (6698 sayılı Kanun)

- **Rol:** Ürünlerimiz müşterinin (veri sorumlusu) adına veriyi işler → **veri işleyen**. Her müşteriyle veri işleme sözleşmesi, teknik/idari tedbirler, alt işleyen listesi.
- **2024 değişikliği:** 7499 sayılı Kanun (RG 12.03.2024, sayı 32487) KVKK'nın 6., 9. ve 18. maddelerini değiştirdi; değişiklikler 1 Haziran 2024'te yürürlüğe girdi, eski 9/1 hükmü 1 Eylül 2024'e kadar paralel uygulandı — [KVKK duyurusu](https://www.kvkk.gov.tr/Icerik/7834/6698-Sayili-Kisisel-Verilerin-Korunmasi-Kanununda-Yapilan-Degisiklikler-Hakkinda-Kamuoyu-Duyurusu), [IAPP özeti](https://iapp.org/news/a/turkeys-data-protection-amendments-for-2024-a-closer-look).
- **Yurt dışına aktarım:** Yeterlilik kararı yoksa uygun güvenceler (standart sözleşme, BCR, taahhütname) veya arızi istisnalar. **Standart sözleşme imzadan itibaren 5 iş günü içinde Kuruma bildirilmelidir** (fiziki, KEP veya Standart Sözleşme Bildirim Modülü); standart metinde yalnızca seçimlik maddeler değiştirilebilir — [KVKK duyurusu](https://www.kvkk.gov.tr/Icerik/8170/Yurt-Disina-Kisisel-Veri-Aktariminda-Kullanilacak-Standart-Sozlesmelerde-Dikkat-Edilmesi-Gereken-Hususlara-Iliskin-Kamuoyu-Duyurusu), [Bildirim Modülü](https://www.kvkk.gov.tr/Icerik/8043/Standart-Sozlesme-Bildirim-Modulu-Hakkinda-Kamuoyu-Duyurusu).
  - **Pratik etki:** Vercel (ABD), OpenAI/Anthropic (ABD) gibi servislere kişisel veri gönderilirse yurt dışı aktarım olur. Tasarım kararı: **ses ve numara gibi kişisel veriler Türkiye'de işlenir; LLM'e yalnızca maskelenmiş metadata gider.** Bu karar kurulamıyorsa standart sözleşme süreci işletilmelidir ⚖️.
- **Çağrı kayıtlarına ilişkin Kurul kararları:**
  - 2022/224: Çağrı merkezi aydınlatması ilgili kişinin talebine bağlı değildir; ispat yükü veri sorumlusundadır — [karar](https://www.kvkk.gov.tr/Icerik/7296/2022-224).
  - 2023/1548: Ses kaydı yasal saklama süresi dolmadan imha edilmemeli; şifreli saklama — [karar](https://kvkk.gov.tr/Icerik/7777/2023-1548). → KayıtGüvence'nin "saklama/imha uyumu" raporu için dayanak.
  - 2023/1050: Banka sır saklama yükümlülüğü ile ses kaydının ilgili kişiyle paylaşımı — [karar](https://kvkk.gov.tr/Icerik/7769/2023-1050).
  - 2020/504: Çağrı merkezi kaydına geniş personel erişimi; maskeleme tedbirleri — [karar](https://www.kvkk.gov.tr/Icerik/6932/2020-504). → SesMaske ve rol bazlı erişim için dayanak.
- **Biyometrik veri:** Ses yalnızca kayıt/kalite amacıyla işleniyorsa genel kişisel veridir; kimlik doğrulama (ses biyometrisi) amacıyla işleniyorsa özel nitelikli veridir (6. madde). SesKalkan bu nedenle yüksek regülasyon yükü taşır.
- **Saklama süresi:** Sektöre göre değişir (bankacılık, sermaye piyasası, tüketici mevzuatı). Kesin süreler sektör mevzuatından teyit edilmeli ⚖️.

## 3. Bankacılık ve finans müşterileri

- **BDDK Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik** (RG 15.03.2020, sayı 31069; 1 Temmuz 2020 yürürlük): birincil ve ikincil sistemler ve yedekler yurt içinde bulunmalı; bulut hizmeti, sistemler yurt içinde olmak kaydıyla kullanılabilir — [Alomaliye (RG metni)](https://www.alomaliye.com/2020/03/15/bankalarin-bilgi-sistemleri-ve-elektronik-bankacilik), [BDDK mevzuat](https://www.bddk.org.tr/Mevzuat/Liste/134), [KPMG özeti](https://assets.kpmg.com/content/dam/kpmg/tr/pdf/2025/02/w7_Finans%20Kuruluşları%20için%20Topluluk%20Bulut%20Kullanımı%20Danışmanlığı.pdf).
  - **Pratik etki:** Bankalara satılacak KayıtGüvence/CXGözlem için **on-prem veya Türkiye'de barındırılan** sürüm şart. Ürünün banka için "destek hizmeti" sayılıp sayılmayacağı ve ilgili BDDK destek hizmeti düzenlemesi kapsamı ⚖️.
- Aracı kurumlarda telefonla emir kayıtları için SPK düzenlemeleri ⚖️ (saklama süresi ve format doğrulanmadı).

## 4. BTK ve elektronik haberleşme

- Elektronik haberleşme hizmeti/şebekesi sunmak BTK yetkilendirmesi gerektirir (5809 s. Kanun; [BTK başvuru adımları](https://www.btk.gov.tr/en/yetkilendirme-icin-basvuru-adimlari)). BTK bültenine göre 2023 sonunda verilen yetkilendirme sayısı 854'tü.
- Önerilen ürünler hizmet sunmaz; HatNabzı ve AjanSınav test çağrılarını lisanslı bir operatörden **abone olarak** alınan hatlardan yapar. Otomatik çağrı başlatmanın operatörün abonelik sözleşmesine/adil kullanım koşullarına uygunluğu ve yalnızca müşterinin yazılı izin verdiği kendi numaralarının aranması gerekir ⚖️.
- Numara taşıma ve tahsis BTK düzenlemesindedir (Numara Taşınabilirliği Yönetmeliği, RG 02.07.2009, sayı 27276); numara envanteri/taşıma ürünleri operatör entegrasyonuna bağımlı olduğu için önceliklendirilmedi.
- Operatörler için ayrıca "Elektronik Haberleşme Sektörüne İlişkin Kişisel Verilerin İşlenmesi ve Gizliliğinin Korunması" düzenlemesi geçerlidir; operatör müşterisine satılan ürünlerde (SIPKopilot sağlayıcı planı) trafik verisinin işlenmesi bu çerçevede değerlendirilmeli ⚖️.

## 5. Satış/pazarlama: ticari elektronik ileti

- 6563 sayılı Kanun ve Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik: tacir/esnaf alıcılara önceden onay şartı aranmaz, ancak alıcı ret hakkını kullanmışsa gönderilemez; sonraki değişiklikle tacir/esnaf adreslerinin İYS'ye kaydedilip ret durumunun İYS üzerinden kontrol edilmesi öngörülmüştür; gönderici İYS'ye kayıt olmalıdır — [Ticaret Bakanlığı](https://ticaret.gov.tr/ic-ticaret/ticari-elektronik-iletiler/genel-bilgiler), [yönetmelik metni](https://www.lexpera.com.tr/mevzuat/yonetmelikler/ticari-iletisim-ve-ticari-elektronik-iletiler-hakkinda-yonetmelik).
- Kurumsal çalışanın kişisel adına (ad.soyad@şirket) gönderilen e-postanın "tacir adresi" sayılıp sayılmayacağı net değil ⚖️. Kişisel iş e-postası toplamak ayrıca KVKK kapsamındadır.
- **Öneri:** İlk aşamada düşük hacimli, kişiselleştirilmiş, ret bağlantılı e-posta + LinkedIn mesajı; İYS kaydı ve hukuk görüşü alınmadan toplu kampanya yapılmamalı.

## 6. GDPR (global satış)

- AB müşterileri için veri işleme sözleşmesi (Madde 28), AB içinde barındırma seçeneği, alt işleyen listesi; Türkiye'den AB'ye hizmet verirken AB→Türkiye aktarımı için SCC gerekir (Türkiye için AB yeterlilik kararı yok).

## 7. Kurumsal bilgi güvenliği gereksinimleri

- Bankalar/BPO'lar tipik olarak: ISO 27001 (veya yol haritası), sızma testi raporu, güvenlik soru formu, SSO, denetim kaydı, veri silme taahhüdü ister. İlk 6 ayda ISO 27001 maliyetli olabilir; erken aşamada **on-prem kurulum + salt-okunur erişim** güvenlik incelemesini kısaltır.

## 8. Özet risk matrisi (en iyi 5)

| Ürün | Ana regülasyon riski | Azaltma |
|---|---|---|
| KayıtGüvence | Ses/CDR kişisel veri; banka dış hizmet kuralları | On-prem ajan; buluta yalnızca sayısal özet |
| HatNabzı | Otomatik arama ve operatör koşulları ⚖️ | Yalnızca müşterinin yazılı izinli kendi numaraları; lisanslı operatör hattı |
| CXGözlem | Platform verisinde müşteri numaraları | Numara maskeleme; TR/AB barındırma |
| SIPKopilot | Pcap'lerde numara/IP | Yüklemede maskeleme, 7 gün otomatik silme |
| AjanSınav | Üretim izlemede gerçek müşteri sesi | Test modu sentetik; üretim izleme müşteride/TR'de |
