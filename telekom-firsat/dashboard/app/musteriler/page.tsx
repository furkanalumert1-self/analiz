import CustomersTable from '@/components/CustomersTable';
import { loadCustomers, opp } from '@/lib/data';
export const metadata = { title: 'Potansiyel Müşteriler · Telekom Fırsat' };
export default function Page() {
  const rows = loadCustomers();
  const top5 = opp.firsatlar.filter(o => ['kayit-guvence', 'hat-nabzi', 'cx-gozlem', 'sip-kopilot', 'ses-ajan-test'].includes(o.id));
  const names = Object.fromEntries(top5.map(o => [o.id, o.ad.split(' — ')[0]]));
  return (<>
    <h1>Potansiyel Müşteriler</h1>
    <p className="sub">En iyi 5 ürün için Türkiye'den (ve SIPKopilot için global) ürün başına 20+ şirket · yalnızca şirket düzeyi bilgi</p>
    {rows ? <CustomersTable rows={rows} names={names} /> : (
      <div className="callout warn">
        <b>Bu liste herkese açık sürümde gizlenmiştir.</b>
        <p className="small">Potansiyel müşteri listesi (101 şirket) varsayılan olarak özel tutulur. Yerelde görmek için <code>research/potential-customers.csv</code> dosyasını açın veya dashboard'u <code>npm run build:private</code> ile derleyin.</p>
        <div className="grid g3">{top5.map(o => <div className="card" key={o.id}><strong>{names[o.id]}</strong><div className="muted small">{o.hedef}</div><div className="small">Karar verici: {o.karar_verici.join(', ')}</div></div>)}</div>
      </div>
    )}
  </>);
}
