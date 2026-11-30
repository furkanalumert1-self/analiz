import OpportunitiesExplorer from '@/components/OpportunitiesExplorer';
import { opp } from '@/lib/data';
export const metadata = { title: 'En İyi 20 Fırsat · Telekom Fırsat' };
export default function Page() {
  return (<><h1>En İyi 20 Fırsat</h1><p className="sub">11 kriterli ağırlıklı puanlama (0–100) · satıra tıklayınca ayrıntı açılır</p>
    <OpportunitiesExplorer items={opp.firsatlar} labels={opp.meta.kriterler} weights={opp.meta.agirliklar} /></>);
}
