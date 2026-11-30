'use client';
import { useState } from 'react';
const PRESETS: Record<string, { arpa: number; varp: number; fixed: number; label: string }> = {
  'kayit-guvence': { arpa: 900, varp: 10, fixed: 2500, label: 'KayıtGüvence' },
  'hat-nabzi': { arpa: 400, varp: 25, fixed: 2000, label: 'HatNabzı' },
  'cx-gozlem': { arpa: 1200, varp: 12, fixed: 2500, label: 'CXGözlem' },
  'sip-kopilot': { arpa: 150, varp: 20, fixed: 1500, label: 'SIPKopilot' },
  'ses-ajan-test': { arpa: 450, varp: 35, fixed: 2000, label: 'AjanSınav' },
};
function R({ l, v, set, min, max, step = 1, suf = '' }: { l: string; v: number; set: (x: number) => void; min: number; max: number; step?: number; suf?: string }) {
  return (
    <label className="range">{l}: <b>{v.toLocaleString('tr-TR')}{suf}</b><input type="range" min={min} max={max} step={step} value={v} onChange={e => set(Number(e.target.value))} /></label>
  );
}
const fmt = (n: number) => n.toLocaleString('tr-TR', { maximumFractionDigits: 0 }) + ' $';
export default function RevenueCalc() {
  const [key, setKey] = useState('kayit-guvence');
  const [arpa, setArpa] = useState(900); const [varp, setVarp] = useState(10); const [fixed, setFixed] = useState(2500);
  const [n, setN] = useState(16); const [target, setTarget] = useState(10000); const [churn, setChurn] = useState(2); const [growth, setGrowth] = useState(3);
  const pick = (k: string) => { const p = PRESETS[k]; setKey(k); setArpa(p.arpa); setVarp(p.varp); setFixed(p.fixed); };
  const gross = n * arpa; const net = gross * (1 - varp / 100) - fixed;
  const need = Math.ceil((target + fixed) / (arpa * (1 - varp / 100)));
  let c = 0, month = 0; const curve: number[] = [];
  while (month < 36) { c = c * (1 - churn / 100) + growth; curve.push(c); month++; }
  const reach = curve.findIndex(x => x >= need);
  return (
    <div className="grid g2">
      <div className="card grid">
        <div className="toolbar">{Object.entries(PRESETS).map(([k, p]) => <button key={k} className={`btn ${key === k ? 'primary' : ''}`} onClick={() => pick(k)}>{p.label}</button>)}</div>
        <R l="Müşteri başı aylık gelir (ARPA)" v={arpa} set={setArpa} min={20} max={3000} step={10} suf=" $" />
        <R l="Değişken maliyet oranı" v={varp} set={setVarp} min={0} max={60} suf=" %" />
        <R l="Sabit aylık gider" v={fixed} set={setFixed} min={0} max={8000} step={100} suf=" $" />
        <R l="Müşteri sayısı" v={n} set={setN} min={0} max={200} />
        <R l="Net gelir hedefi" v={target} set={setTarget} min={1000} max={30000} step={500} suf=" $" />
        <R l="Aylık yeni müşteri" v={growth} set={setGrowth} min={0} max={20} />
        <R l="Aylık kayıp (churn)" v={churn} set={setChurn} min={0} max={10} suf=" %" />
      </div>
      <div className="card grid">
        <div><div className="muted small">Brüt aylık ciro</div><div className="result">{fmt(gross)}</div></div>
        <div><div className="muted small">Net aylık gelir (vergi öncesi)</div><div className={`result ${net >= 0 ? 'pos' : 'neg'}`}>{fmt(net)}</div></div>
        <div><div className="muted small">{fmt(target)} net için gereken müşteri</div><div className="result">{need}</div></div>
        <div><div className="muted small">Bu büyüme/kayıp hızında hedefe ulaşma</div><div className="result">{reach >= 0 ? `${reach + 1}. ay` : '36 ayda ulaşılamıyor'}</div>
          <div className="muted small">Kararlı durum müşteri sayısı ≈ {churn > 0 ? Math.round(growth / (churn / 100)) : '∞'}</div></div>
        <p className="muted small">Formül: Net = Müşteri × ARPA × (1 − değişken oran) − sabit gider. Vergi ve kurucu maaşı dahil değildir. Varsayılan değerler <i>pricing-strategy.md</i> "normal" senaryosudur.</p>
      </div>
    </div>
  );
}
