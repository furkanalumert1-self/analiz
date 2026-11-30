import Md from '@/components/Md';
import RevenueCalc from '@/components/RevenueCalc';
export const metadata = { title: 'Fiyatlandırma ve Gelir · Telekom Fırsat' };
export default function Page() {
  return (<><h1>Fiyatlandırma ve Gelir Simülasyonu</h1><p className="sub">10.000 $/ay net hedef için gereken müşteri sayısı</p>
    <RevenueCalc /><h2>Fiyat planları ve senaryolar</h2><Md file="pricing-strategy.md" /></>);
}
