import Link from 'next/link';
import { opp, products, turkey } from '@/lib/data';

export default function Home() {
  const top = opp.firsatlar.slice(0, 5);
  const noComp = opp.firsatlar.filter(o => o.rekabet_sinifi === 1).length;
  const byCat = Object.entries(turkey.kategoriler).map(([k, v]) => [k, v, products.filter(p => p.kategori === k).length] as const);
  const maxCat = Math.max(...byCat.map(c => c[2]));
  return (
    <>
      <h1>Yönetici Özeti</h1>
      <p className="sub">Amerika ve Avrupa'daki VoIP/telekom yazılımlarından Türkiye'ye uyarlanabilecek ürün fırsatları · Araştırma tarihi 30 Kasım 2026</p>

      <div className="grid g4">
        <div className="card stat"><div className="v">{products.length}</div><div className="l">Global ürün incelendi</div></div>
        <div className="card stat"><div className="v">20</div><div className="l">Puanlanan fırsat</div></div>
        <div className="card stat"><div className="v">{noComp}</div><div className="l">Türkiye'de doğrudan rakip tespit edilemeyen</div></div>
        <div className="card stat"><div className="v">512</div><div className="l">Problem sinyali (392 Reddit + 120 G2)</div></div>
      </div>

      <h2>Önerilen yol</h2>
      <div className="callout">
        <b>Tek ürün: "Contact Center Güvence Platformu" — HatNabzı ile başla, KayıtGüvence'ye genişle.</b>
        <p className="small">İkisi de aynı soruyu cevaplıyor: <i>olması gereken oldu mu?</i> (Hat cevap verdi mi? Çağrı kaydedildi mi?) HatNabzı entegrasyonsuz satılır ve ilk 30 günde ücretli müşteri potansiyeli taşır; KayıtGüvence yüksek gelirli, rekabeti en düşük ve teknik geçmişle (Verint, Avaya, Genesys, SQL Server, RTP) en uyumlu üründür.</p>
      </div>
      <div className="grid g3">
        <div className="card"><span className="badge b-acc">En hızlı gelir</span><h3 style={{ margin: '8px 0 4px' }}>HatNabzı</h3><p className="small muted">0850/444 numara ve IVR sentetik izleme · MVP 3–4 hafta · entegrasyon gerekmez</p></div>
        <div className="card"><span className="badge b-acc">En düşük rekabet</span><h3 style={{ margin: '8px 0 4px' }}>KayıtGüvence</h3><p className="small muted">Çok üreticili kayıt bütünlüğü denetçisi · Türkiye'de bağımsız ürün tespit edilemedi</p></div>
        <div className="card"><span className="badge b-acc">En yüksek ölçek</span><h3 style={{ margin: '8px 0 4px' }}>SIPKopilot</h3><p className="small muted">PCAP/HEP için AI destekli SIP arıza analizi · global self-servis</p></div>
      </div>

      <h2>En iyi 5 fırsat</h2>
      <div className="table-wrap"><table>
        <thead><tr><th>#</th><th>Fırsat</th><th className="num-cell">Puan</th><th>Kanıt</th><th>MVP</th><th>Tahmini fiyat</th></tr></thead>
        <tbody>{top.map(o => (
          <tr key={o.id}><td className="muted">{o.sira}</td><td><strong>{o.ad.split(' — ')[0]}</strong><div className="muted small">{o.ozet}</div></td>
            <td className="num-cell"><b>{o.skor}</b><div className="bar"><span style={{ width: `${o.skor}%` }} /></div></td>
            <td><span className={`badge b-${o.kanit}`}>{o.kanit}</span></td><td className="small">{o.mvp_sure}</td><td className="small">{o.fiyat}</td></tr>
        ))}</tbody>
      </table></div>

      <div className="grid g2" style={{ marginTop: 16 }}>
        <div className="card">
          <strong>İncelenen ürünlerin kategori dağılımı</strong>
          <div style={{ marginTop: 10 }}>
            {byCat.map(([k, v, n]) => (
              <div key={k} style={{ display: 'grid', gridTemplateColumns: '1fr 140px 28px', gap: 8, alignItems: 'center', margin: '6px 0' }}>
                <span className="small">{k} · {v}</span><div className="bar"><span style={{ width: `${(n / maxCat) * 100}%` }} /></div><span className="small num-cell">{n}</span>
              </div>
            ))}
          </div>
        </div>
        <div className="card">
          <strong>Kanıt ve sınırlamalar</strong>
          <ul className="small">
            <li>Hiçbir fırsat Türkiye'de müşteri görüşmesiyle doğrulanmadı; tüm fırsatların kanıt güveni orta veya düşük.</li>
            <li>"Rakip tespit edilemedi" ≠ "rakip yok"; entegratörlerin özel çözümleri görünmez.</li>
            <li>Apify harcaması kullanıcı sınırıyla 2 $ altında tutuldu (≈1,56 $); Capterra verisi toplanamadı.</li>
            <li>Fiyatlar öneridir; global fiyatların çoğu teklif bazlı.</li>
          </ul>
          <Link href="/kaynaklar/">Tüm sınırlamalar ve kaynaklar →</Link>
        </div>
      </div>
    </>
  );
}
