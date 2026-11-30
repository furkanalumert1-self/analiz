'use client';
import { useMemo, useState } from 'react';
import type { Customer } from '@/lib/data';
import { exportBoth } from '@/lib/export';
export default function CustomersTable({ rows, names }: { rows: Customer[]; names: Record<string, string> }) {
  const [p, setP] = useState(''); const [q, setQ] = useState('');
  const f = useMemo(() => rows.filter(r => (!p || r.urun_id === p) && (!q || (r.sirket + r.sektor + r.neden).toLocaleLowerCase('tr').includes(q.toLocaleLowerCase('tr')))), [rows, p, q]);
  const ex = exportBoth('potansiyel-musteriler', f as unknown as Record<string, unknown>[]);
  return (<>
    <div className="toolbar">
      <input type="search" placeholder="Şirket, sektör ara…" value={q} onChange={e => setQ(e.target.value)} />
      <select value={p} onChange={e => setP(e.target.value)}><option value="">Tüm ürünler</option>{Object.entries(names).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</select>
      <button className="btn" onClick={ex.csv}>CSV</button><button className="btn" onClick={ex.json}>JSON</button>
    </div>
    <div className="table-wrap"><table>
      <thead><tr><th>Ürün</th><th>Şirket</th><th>Sektör</th><th>Şehir</th><th>Büyüklük</th><th>Neden</th><th>Karar verici</th></tr></thead>
      <tbody>{f.map((r, i) => <tr key={i}><td className="small">{names[r.urun_id]}</td><td><a href={r.web} target="_blank" rel="noopener noreferrer">{r.sirket}</a></td><td className="small">{r.sektor}</td><td className="small">{r.sehir}</td><td className="small">{r.buyukluk}</td><td className="small">{r.neden}</td><td className="small">{r.karar_verici}</td></tr>)}</tbody>
    </table></div>
  </>);
}
