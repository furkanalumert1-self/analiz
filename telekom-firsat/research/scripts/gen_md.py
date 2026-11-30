"""top-20-opportunities.md ve sources.md dosyalarını JSON verisinden üretir."""
import json, os
RES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
o = json.load(open(os.path.join(RES, "opportunity-ranking.json"), encoding="utf-8"))
p = json.load(open(os.path.join(RES, "global-products.json"), encoding="utf-8"))
SIN = {1:"Türkiye'de doğrudan rakip tespit edilemedi",2:"Sınırlı sayıda rakip",3:"Yabancı ürün var, pahalı/yerelleştirilmemiş",
       4:"Yerli çözüm var, önemli özellikler eksik",5:"Rekabet yüksek",6:"Talep/rekabet doğrulanamadı"}
W = o["meta"]["agirliklar"]; L = o["meta"]["kriterler"]
md = ["# En İyi 20 Fırsat", "", "Tarih: 2026-11-30. Puan = Σ(kriter puanı 0–10 × ağırlık) / 10. Kanıt güven seviyesi puandan ayrı okunmalı: **düşük kanıtlı fırsatlar doğrulanmış fırsatlarla eş tutulmamalıdır.**", "",
      "| Sıra | Fırsat | Puan | Kanıt | Rekabet sınıfı | MVP | Teknik | Satış |", "|---|---|---:|---|---|---|---|---|"]
for f in o["firsatlar"]:
    md.append(f"| {f['sira']} | {f['ad']} | {f['skor']} | {f['kanit']} | {f['rekabet_sinifi']} | {f['mvp_sure']} | {f['teknik_zorluk']} | {f['satis_zorlugu']} |")
md += ["", "Rekabet sınıfları: " + " · ".join(f"{k} = {v}" for k, v in SIN.items()), "", "## Puan kırılımı", "",
       "| Fırsat | " + " | ".join(f"{L[k]} (×{w})" for k, w in W.items()) + " |", "|---|" + "---:|" * len(W)]
for f in o["firsatlar"]:
    md.append(f"| {f['ad'].split(' — ')[0]} | " + " | ".join(str(f['puan'][k]) for k in W) + " |")
for f in o["firsatlar"]:
    md += ["", f"## {f['sira']}. {f['ad']}", "", f"**Tek cümle:** {f['ozet']}", "",
           f"- **Çözülen problem:** {f['problem']}",
           f"- **Global örnekler:** " + ", ".join(f"[{n}]({u})" for n, u in zip(f['global_ornekler'], f['global_web'] + [''] * 9) if u) + ("" if len(f['global_web']) >= len(f['global_ornekler']) else " · " + ", ".join(f['global_ornekler'][len(f['global_web']):])),
           f"- **Türkiye'deki rakipler:** {f['tr_rakipler']}",
           f"- **Türkiye'deki boşluk:** {f['tr_bosluk']} (Sınıf {f['rekabet_sinifi']}: {SIN[f['rekabet_sinifi']]})",
           f"- **Hedef müşteri:** {f['hedef']}",
           f"- **Karar vericiler:** {', '.join(f['karar_verici'])}",
           f"- **Tahmini fiyat:** {f['fiyat']}",
           f"- **MVP süresi / teknik zorluk / satış zorluğu:** {f['mvp_sure']} / {f['teknik_zorluk']} / {f['satis_zorlugu']}",
           f"- **Entegrasyon:** {f['entegrasyon']}",
           f"- **Riskler:** {'; '.join(f['riskler'])}",
           f"- **Ağırlıklı puan:** {f['skor']} / 100 · **Kanıt güveni:** {f['kanit']}"]
open(os.path.join(RES, "top-20-opportunities.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")

# sources.md
src = ["# Kaynaklar", "", "Erişim tarihi: 2026-11-30. Ürün kaynakları `global-products.json` içindeki her kayıtta ayrıca yer alır.", "",
       "## Apify ile toplanan veri", "", "| Actor | Amaç | Sonuç | Maliyet |", "|---|---|---|---|",
       "| `automation-lab/reddit-scraper` | 20 sorgu, problem sinyalleri | 392 gönderi | 0,45 $ (+0,34 $ iptal edilen yinelenen çalıştırma) |",
       "| `zen-studio/g2-reviews-scraper` | Cyara, Genesys Cloud CX, NICE CXone, Avaya Experience Platform | 120 yorum | 0,78 $ (+Verint için 0 sonuçlu çalıştırma) |",
       "| `zen-studio/capterra-reviews-scraper` | Spearline, Dubber, Cyara | Başarısız (actor exit 1) | 0,02 $ |",
       "| `trudax/reddit-scraper-lite` | — | Reddit oturum token'ı gerektirdi, çalışmadı | 0 $ |",
       "| **Toplam** | | | **≈1,56 $** (kullanıcı sınırı 2 $) |", "",
       "## Ürün ve pazar kaynakları", ""]
seen = set()
for x in p:
    for u in x["kaynaklar"]:
        if u not in seen:
            seen.add(u); src.append(f"- [{x['sirket']} — {x['urun']}]({u})")
src += ["", "## Türkiye, regülasyon ve pazar kaynakları", ""]
extra = [
 ("KVKK — Standart Sözleşmeler","https://kvkk.gov.tr/Icerik/7991/Standard-Contracts"),
 ("KVKK — Standart sözleşmelerde dikkat edilecek hususlar (5 iş günü bildirim)","https://www.kvkk.gov.tr/Icerik/8170/Yurt-Disina-Kisisel-Veri-Aktariminda-Kullanilacak-Standart-Sozlesmelerde-Dikkat-Edilmesi-Gereken-Hususlara-Iliskin-Kamuoyu-Duyurusu"),
 ("KVKK — Standart Sözleşme Bildirim Modülü","https://www.kvkk.gov.tr/Icerik/8043/Standart-Sozlesme-Bildirim-Modulu-Hakkinda-Kamuoyu-Duyurusu"),
 ("KVKK — Yurt dışına aktarım","https://www.kvkk.gov.tr/Icerik/2053/Yurtdisina-Aktarim"),
 ("KVKK Kurul kararı 2022/224 (çağrı merkezi aydınlatma)","https://www.kvkk.gov.tr/Icerik/7296/2022-224"),
 ("KVKK Kurul kararı 2023/1548 (ses kaydı saklama)","https://kvkk.gov.tr/Icerik/7777/2023-1548"),
 ("KVKK Kurul kararı 2023/1050 (banka ses kaydı paylaşımı)","https://kvkk.gov.tr/Icerik/7769/2023-1050"),
 ("KVKK Kurul kararı 2020/504 (çağrı kaydına erişim/maskeleme)","https://www.kvkk.gov.tr/Icerik/6932/2020-504"),
 ("BTK — Yetkilendirme için başvuru adımları","https://www.btk.gov.tr/en/yetkilendirme-icin-basvuru-adimlari"),
 ("BTK — Operatörlere tahsisli numaralar","https://www.btk.gov.tr/en/numbers-allocated-to-operators"),
 ("BTK — Pazar verileri bülteni 2025-3","https://www.btk.gov.tr/uploads/pages/iletisim-hizmetleri-istatistikleri/haber-bulteni-2025-3.pdf"),
 ("Dünya — Numara taşıma verileri","https://www.dunya.com/gundem/btk-verileri-acikladi-numara-tasima-nufusun-24-katina-ulasti-haberi-822499"),
 ("Hurriyet Daily News — Çağrı merkezlerinde ~170 bin istihdam","https://hurriyetdailynews.com/call-centers-employ-nearly-170-000-people-study-202932"),
 ("Bianet — 2025'te 175 bin+ çalışan","https://bianet.org/haber/cagri-merkezleri-kulaklikta-musteri-ekranda-performans-baskisi-322178"),
 ("TBB — Banka çağrı merkezi istatistikleri (Aralık 2025)","https://www.alomaliye.com/2026/02/03/2025-aralik-cagri-merkezi-istatistikleri-turkiye-bankalar-birligi/"),
 ("Clutch — Türkiye BPO listesi","https://clutch.co/tr/bpo"),
 ("Webrazzi — Sesvia","https://webrazzi.com/2026/04/17/isletmeler-icin-yapay-zeka-destekli-cagri-merkezi-otomasyonu-sunan-platform-sesvia/"),
 ("Paradergi — Mplus Buzzeasy","https://www.paradergi.com.tr/teknoloji/2025/05/16/mplus-turkiyeden-turkce-destekli-yapay-zeka-hamlesi-buzzeasy"),
 ("Paradergi — Sestek ve Arçelik","https://www.paradergi.com.tr/teknoloji/2026/01/16/sestek-ve-arcelikten-cagri-merkezi-yonetiminde-yapay-zeka-cozumu"),
 ("Paradergi — Sestek","https://www.paradergi.com.tr/teknoloji/2026/03/06/ses-analizinde-dunya-devi-bir-turk"),
 ("Verimor — Görüşme kaydı","https://www.verimor.com.tr/?p=3860"),
 ("Karel — Bulut santral broşürü","https://www.karel.com.tr/sites/default/files/data/karel_bulut_santral_brosur.pdf"),
 ("KoçSistem — Avaya platinum ortaklığı","https://www.kocsistem.com.tr/en/corporate/discover/press-releases/detail/koc-sistem-avaya-nin-en-yuksek-dereceli-cozum-ortaklarindan-biri-oldu"),
 ("Genesys — Türkiye Partner Day","https://www.genesys.com/events/genesys-turkiye-partner-day"),
 ("DergiPark — Netgsm/Hacettepe SIP diyalog analitiği","https://dergipark.org.tr/en/download/article-file/873766"),
 ("Avaya — PSN020360u üçüncü taraf uygulama desteği","https://support.avaya.com/css/public/documents/101051829"),
 ("IDT — ASR/ACD/PDD rota kalitesi","https://www.idtexpress.com/blog/asr-acd-pdd-route-quality/"),
 ("Check Point — VoIP santral saldırıları","https://blog.checkpoint.com/security/whos-calling-gaza-and-west-bank-hackers-exploit-and-monetize-corporate-voip-phone-system-vulnerability-internationally/"),
 ("Retell AI — Telephony/VoIP Engineer ilanı","https://www.ycombinator.com/companies/retell-ai/jobs/b03bugG-telephony-voip-engineer-remote"),
 ("Reddit — Voice agent'ımı haftada 40 kez aramaktan bıktım","https://www.reddit.com/r/VoiceAutomationAI/comments/1s8w4au/got_tired_of_calling_my_own_voice_agent_40_times/"),
 ("Reddit — Voice agent test araçları karşılaştırması","https://www.reddit.com/r/VoiceAutomationAI/comments/1slzu44/i_compared_every_ai_voice_agent_testing_tool_so/"),
 ("Reddit — Automated IVR Testing","https://www.reddit.com/r/VOIP/comments/1tg3esj/automated_ivr_testing/"),
 ("Reddit — Asterisk IVR test yöntemleri","https://www.reddit.com/r/VOIP/comments/14rl66p/what_are_the_most_common_ways_people_test/"),
 ("Reddit — 80 bin $ SIP sözleşmesi","https://www.reddit.com/r/VOIP/comments/1ll83im/we_are_locked_into_80k_of_pipsip_service_contract/"),
 ("Reddit — Teams calling plan maliyeti","https://www.reddit.com/r/MicrosoftTeams/comments/1y9938u/calling_plans_for_60_users_now_cost_more_than_the/"),
 ("Reddit — Intermittent one-way audio","https://www.reddit.com/r/sysadmin/comments/1ot1ko1/weird_intermittent_oneway_audio_on_a_sip_soft/"),
 ("Reddit — CUBE one way audio","https://www.reddit.com/r/ciscoUC/comments/1d80uhv/one_way_audio/"),
 ("Reddit — Teams Direct Routing kesintisi","https://www.reddit.com/r/MicrosoftTeams/comments/1ulda4v/anyone_experiencing_microsoft_teams_direct/"),
 ("Reddit — Genesys Cloud metrikleri (WFM)","https://www.reddit.com/r/workforcemanagement/comments/1po4hk6/metrics_genesys_cloud/"),
 ("Reddit — Avaya vs modern alternatifler","https://www.reddit.com/r/avaya/comments/1m732py/avaya_vs_modern_alternatives/"),
 ("G2 — Genesys Cloud CX yorumları","https://www.g2.com/products/genesys-cloud-cx/reviews"),
 ("G2 — NICE CXone yorumları","https://www.g2.com/products/nice-cxone/reviews"),
 ("G2 — Cyara yorumları","https://www.g2.com/products/cyara/reviews"),
 ("G2 — Avaya Experience Platform yorumları","https://www.g2.com/products/avaya-experience-platform/reviews"),
]
src += [f"- [{a}]({b})" for a, b in extra]
open(os.path.join(RES, "sources.md"), "w", encoding="utf-8").write("\n".join(src) + "\n")
print("ok", len(seen) + len(extra), "kaynak")
