import { turkey, SINIF } from '@/lib/data';
export const metadata = { title: 'Türkiye Rekabet Haritası · Telekom Fırsat' };
const cls = (s: number) => s === 1 ? 'b-yüksek' : s <= 3 ? 'b-acc' : s === 5 ? 'b-düşük' : 'b-orta';
export default function Page() {
  return (<>
    <h1>Türkiye Rekabet Haritası</h1>
    <p className="sub">Kategori bazında sınıflandırma. "Rakip tespit edilemedi", rakip olmadığı anlamına gelmez.</p>
    <div className="grid g2">
      {turkey.harita.map(h => (
        <div className="card" key={h.kategori}>
          <div style={{ display: 'flex', justifyContent: 'space-between', gap: 8, alignItems: 'baseline' }}>
            <strong>{h.ad}</strong><span className={`badge ${cls(h.sinif)}`}>{h.sinif} · {SINIF[h.sinif]}</span>
          </div>
          <p className="small">{h.yorum}</p>
          <div className="small"><span className="muted">Yerli: </span>{h.yerli.length ? h.yerli.join(', ') : '—'}</div>
          <div className="small"><span className="muted">Yabancı: </span>{h.yabanci.join(', ')}</div>
        </div>
      ))}
    </div>
    <h2>Türkiye'deki oyuncular</h2>
    <div className="table-wrap"><table>
      <thead><tr><th>Oyuncu</th><th>Tür</th><th>Alanlar</th><th>Not</th><th>Kaynak</th></tr></thead>
      <tbody>{turkey.oyuncular.map(o => (
        <tr key={o.ad}><td><a href={o.web} target="_blank" rel="noopener noreferrer">{o.ad}</a></td><td className="small">{o.tur}</td>
          <td className="small">{o.alanlar.join(' · ')}</td><td className="small">{o.not_}</td>
          <td className="small">{o.kaynak.map((k, i) => <div key={k}><a href={k} target="_blank" rel="noopener noreferrer">kaynak {i + 1}</a></div>)}</td></tr>
      ))}</tbody>
    </table></div>
  </>);
}
