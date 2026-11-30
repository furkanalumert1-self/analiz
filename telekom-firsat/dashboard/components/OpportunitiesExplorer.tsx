'use client';
import { Fragment, useMemo, useState } from 'react';
import type { Opportunity } from '@/lib/data';
import { exportBoth } from '@/lib/export';

const SIN: Record<number, string> = { 1: 'Rakip tespit edilemedi', 2: 'Sınırlı rakip', 3: 'Yabancı, pahalı', 4: 'Yerli var, eksik', 5: 'Yüksek rekabet', 6: 'Doğrulanamadı' };
export default function OpportunitiesExplorer({ items, labels, weights }: { items: Opportunity[]; labels: Record<string, string>; weights: Record<string, number> }) {
  const [q, setQ] = useState(''); const [comp, setComp] = useState(''); const [tech, setTech] = useState(''); const [ev, setEv] = useState('');
  const [sort, setSort] = useState<'skor' | 'ad'>('skor'); const [open, setOpen] = useState<string | null>(null); const [cmp, setCmp] = useState<string[]>([]);
  const techs = Array.from(new Set(items.map(i => i.teknik_zorluk)));
  const rows = useMemo(() => {
    const s = q.toLocaleLowerCase('tr');
    const r = items.filter(o => (!comp || String(o.rekabet_sinifi) === comp) && (!tech || o.teknik_zorluk === tech) && (!ev || o.kanit === ev) &&
      (!s || (o.ad + o.ozet + o.problem + o.hedef).toLocaleLowerCase('tr').includes(s)));
    return [...r].sort((a, b) => sort === 'skor' ? b.skor - a.skor : a.ad.localeCompare(b.ad, 'tr'));
  }, [items, q, comp, tech, ev, sort]);
  const flat = rows.map(o => ({ sira: o.sira, ad: o.ad, skor: o.skor, kanit: o.kanit, rekabet_sinifi: o.rekabet_sinifi, mvp: o.mvp_sure, teknik: o.teknik_zorluk, satis: o.satis_zorlugu, fiyat: o.fiyat, hedef: o.hedef, ...o.puan }));
  const ex = exportBoth('firsatlar', flat);
  const toggle = (id: string) => setCmp(c => c.includes(id) ? c.filter(x => x !== id) : c.length >= 3 ? c : [...c, id]);
  const compared = items.filter(o => cmp.includes(o.id));
  return (
    <>
      <div className="toolbar">
        <input type="search" placeholder="Fırsat ara…" value={q} onChange={e => setQ(e.target.value)} />
        <select value={comp} onChange={e => setComp(e.target.value)}><option value="">Tüm rekabet seviyeleri</option>{Object.entries(SIN).map(([k, v]) => <option key={k} value={k}>{k} · {v}</option>)}</select>
        <select value={tech} onChange={e => setTech(e.target.value)}><option value="">Tüm teknik zorluklar</option>{techs.map(t => <option key={t}>{t}</option>)}</select>
        <select value={ev} onChange={e => setEv(e.target.value)}><option value="">Tüm kanıt seviyeleri</option><option>orta</option><option>düşük</option></select>
        <select value={sort} onChange={e => setSort(e.target.value as 'skor' | 'ad')}><option value="skor">Puana göre sırala</option><option value="ad">Ada göre sırala</option></select>
        <button className="btn" onClick={ex.csv}>CSV</button><button className="btn" onClick={ex.json}>JSON</button>
      </div>
      <div className="callout warn small">Kanıt güveni <b>düşük</b> olan fırsatlar, puanı yüksek olsa bile doğrulanmış fırsatlarla eşdeğer değildir. Hiçbir fırsat Türkiye'de müşteri görüşmesiyle doğrulanmadı.</div>
      <div className="table-wrap"><table>
        <thead><tr><th></th><th>#</th><th>Fırsat</th><th className="num-cell">Puan</th><th>Kanıt</th><th>Rekabet</th><th>MVP</th><th>Teknik</th><th>Satış</th></tr></thead>
        <tbody>
          {rows.map(o => (
            <Fragment key={o.id}>
              <tr key={o.id} className="clickable" onClick={() => setOpen(open === o.id ? null : o.id)}>
                <td onClick={e => e.stopPropagation()}><input type="checkbox" aria-label="Karşılaştır" checked={cmp.includes(o.id)} onChange={() => toggle(o.id)} /></td>
                <td className="muted">{o.sira}</td>
                <td><strong>{o.ad.split(' — ')[0]}</strong><div className="muted small">{o.ad.split(' — ')[1]}</div></td>
                <td className="num-cell"><b>{o.skor}</b><div className="bar"><span style={{ width: `${o.skor}%` }} /></div></td>
                <td><span className={`badge b-${o.kanit}`}>{o.kanit}</span></td>
                <td className="small">{o.rekabet_sinifi} · {SIN[o.rekabet_sinifi]}</td>
                <td className="small">{o.mvp_sure}</td><td className="small">{o.teknik_zorluk}</td><td className="small">{o.satis_zorlugu}</td>
              </tr>
              {open === o.id && (
                <tr key={`d${o.id}`}><td></td><td colSpan={8}>
                  <p>{o.ozet}</p>
                  <dl className="detail kv">
                    <dt>Problem</dt><dd>{o.problem}</dd>
                    <dt>Global örnekler</dt><dd>{o.global_ornekler.map((g, i) => o.global_web[i] ? <span key={g}><a href={o.global_web[i]} target="_blank" rel="noopener noreferrer">{g}</a>{i < o.global_ornekler.length - 1 ? ', ' : ''}</span> : <span key={g}>{g}{i < o.global_ornekler.length - 1 ? ', ' : ''}</span>)}</dd>
                    <dt>Türkiye rakipleri</dt><dd>{o.tr_rakipler}</dd>
                    <dt>Pazar boşluğu</dt><dd>{o.tr_bosluk}</dd>
                    <dt>Hedef müşteri</dt><dd>{o.hedef}</dd>
                    <dt>Karar vericiler</dt><dd>{o.karar_verici.join(', ')}</dd>
                    <dt>Fiyat</dt><dd>{o.fiyat}</dd>
                    <dt>Entegrasyon</dt><dd>{o.entegrasyon}</dd>
                    <dt>Riskler</dt><dd>{o.riskler.join(' · ')}</dd>
                    <dt>Puan kırılımı</dt><dd><div className="chips">{Object.entries(o.puan).map(([k, v]) => <span key={k} className="badge">{labels[k]} ×{weights[k]}: <b>{v}</b></span>)}</div></dd>
                  </dl>
                </td></tr>
              )}
            </Fragment>
          ))}
        </tbody>
      </table></div>
      {compared.length > 1 && (
        <div className="compare"><h2>Karşılaştırma</h2><div className="table-wrap"><table>
          <thead><tr><th>Kriter</th>{compared.map(o => <th key={o.id}>{o.ad.split(' — ')[0]}</th>)}</tr></thead>
          <tbody>
            <tr><td className="muted">Ağırlıklı puan</td>{compared.map(o => <td key={o.id}><b>{o.skor}</b></td>)}</tr>
            {Object.keys(weights).map(k => <tr key={k}><td className="muted">{labels[k]} (×{weights[k]})</td>{compared.map(o => <td key={o.id}>{o.puan[k]}</td>)}</tr>)}
            <tr><td className="muted">Fiyat</td>{compared.map(o => <td key={o.id} className="small">{o.fiyat}</td>)}</tr>
            <tr><td className="muted">Kanıt</td>{compared.map(o => <td key={o.id}>{o.kanit}</td>)}</tr>
          </tbody>
        </table></div></div>
      )}
    </>
  );
}
