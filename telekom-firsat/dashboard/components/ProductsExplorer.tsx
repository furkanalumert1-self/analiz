'use client';
import { Fragment, useMemo, useState } from 'react';
import type { Product } from '@/lib/data';
import { exportBoth } from '@/lib/export';

export default function ProductsExplorer({ products, cats }: { products: Product[]; cats: Record<string, string> }) {
  const [q, setQ] = useState(''); const [cat, setCat] = useState(''); const [country, setCountry] = useState(''); const [ev, setEv] = useState('');
  const [open, setOpen] = useState<number | null>(null); const [cmp, setCmp] = useState<number[]>([]);
  const countries = useMemo(() => Array.from(new Set(products.map(p => p.merkez_ulke))).sort((a, b) => a.localeCompare(b, 'tr')), [products]);
  const rows = useMemo(() => {
    const s = q.toLocaleLowerCase('tr');
    return products.filter(p => (!cat || p.kategori === cat) && (!country || p.merkez_ulke === country) && (!ev || p.kanit === ev) &&
      (!s || [p.sirket, p.urun, p.problem, p.hedef_musteri, p.ozellikler].join(' ').toLocaleLowerCase('tr').includes(s)));
  }, [products, q, cat, country, ev]);
  const ex = exportBoth('global-urunler', rows as unknown as Record<string, unknown>[]);
  const toggle = (id: number) => setCmp(c => c.includes(id) ? c.filter(x => x !== id) : c.length >= 3 ? c : [...c, id]);
  const compared = products.filter(p => cmp.includes(p.id));
  return (
    <>
      <div className="toolbar">
        <input type="search" placeholder="Şirket, ürün, problem ara…" value={q} onChange={e => setQ(e.target.value)} />
        <select value={cat} onChange={e => setCat(e.target.value)}><option value="">Tüm kategoriler</option>{Object.entries(cats).map(([k, v]) => <option key={k} value={k}>{k} · {v}</option>)}</select>
        <select value={country} onChange={e => setCountry(e.target.value)}><option value="">Tüm ülkeler</option>{countries.map(c => <option key={c}>{c}</option>)}</select>
        <select value={ev} onChange={e => setEv(e.target.value)}><option value="">Tüm kanıt seviyeleri</option><option>yüksek</option><option>orta</option><option>düşük</option></select>
        <button className="btn" onClick={ex.csv}>CSV</button><button className="btn" onClick={ex.json}>JSON</button>
      </div>
      <p className="muted small">{rows.length} / {products.length} ürün · Karşılaştırmak için en fazla 3 satır işaretleyin. Ayrıntı için satıra tıklayın.</p>
      <div className="table-wrap">
        <table>
          <thead><tr><th></th><th>Şirket / Ürün</th><th>Kategori</th><th>Ülke</th><th>Çözdüğü problem</th><th>Fiyat</th><th>Kanıt</th></tr></thead>
          <tbody>
            {rows.map(p => (
              <Fragment key={p.id}>
                <tr key={p.id} className="clickable" onClick={() => setOpen(open === p.id ? null : p.id)}>
                  <td onClick={e => e.stopPropagation()}><input type="checkbox" aria-label="Karşılaştır" checked={cmp.includes(p.id)} onChange={() => toggle(p.id)} /></td>
                  <td><strong>{p.sirket}</strong><div className="muted small">{p.urun}</div></td>
                  <td><span className="badge">{p.kategori}</span></td>
                  <td className="small">{p.merkez_ulke}</td>
                  <td className="small">{p.problem}</td>
                  <td className="small">{p.aylik_fiyat !== 'bilinmiyor' ? p.aylik_fiyat : p.fiyat_modeli}</td>
                  <td><span className={`badge b-${p.kanit}`}>{p.kanit}</span></td>
                </tr>
                {open === p.id && (
                  <tr key={`d${p.id}`}><td></td><td colSpan={6}>
                    <dl className="detail kv">
                      <dt>Web sitesi</dt><dd><a href={p.web} target="_blank" rel="noopener noreferrer">{p.web}</a></dd>
                      <dt>Kuruluş</dt><dd>{p.kurulus_yili}</dd>
                      <dt>Hedef müşteri</dt><dd>{p.hedef_musteri}</dd>
                      <dt>Özellikler</dt><dd>{p.ozellikler}</dd>
                      <dt>Fiyat modeli</dt><dd>{p.fiyat_modeli} · {p.aylik_fiyat}</dd>
                      <dt>Yatırım</dt><dd>{p.yatirim}</dd>
                      <dt>API</dt><dd>{p.api}</dd>
                      <dt>Farklılaşma</dt><dd>{p.farklilasma}</dd>
                      <dt>Türkiye durumu</dt><dd>{p.tr_durumu}</dd>
                      <dt>Kaynaklar</dt><dd>{p.kaynaklar.map(u => <div key={u}><a href={u} target="_blank" rel="noopener noreferrer">{u}</a></div>)}</dd>
                    </dl>
                  </td></tr>
                )}
              </Fragment>
            ))}
          </tbody>
        </table>
      </div>
      {compared.length > 1 && (
        <div className="compare">
          <h2>Karşılaştırma</h2>
          <div className="table-wrap"><table>
            <thead><tr><th>Alan</th>{compared.map(p => <th key={p.id}>{p.sirket}</th>)}</tr></thead>
            <tbody>
              {([['urun', 'Ürün'], ['kategori_ad', 'Kategori'], ['merkez_ulke', 'Ülke'], ['problem', 'Problem'], ['hedef_musteri', 'Hedef'], ['fiyat_modeli', 'Fiyat modeli'], ['aylik_fiyat', 'Aylık fiyat'], ['farklilasma', 'Farklılaşma'], ['tr_durumu', 'Türkiye'], ['kanit', 'Kanıt']] as const)
                .map(([k, l]) => <tr key={k}><td className="muted">{l}</td>{compared.map(p => <td key={p.id} className="small">{String(p[k])}</td>)}</tr>)}
            </tbody>
          </table></div>
        </div>
      )}
    </>
  );
}
