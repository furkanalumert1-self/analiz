import Md from '@/components/Md';
export const metadata = { title: 'Teknik Mimari ve MVP Planları · Telekom Fırsat' };
export default function Page() {
  return (<><h1>Teknik Mimari ve MVP Planları</h1><p className="sub">Önerilen teknoloji yığını ve veri akışları</p><Md file="technical-architecture.md" /></>);
}
