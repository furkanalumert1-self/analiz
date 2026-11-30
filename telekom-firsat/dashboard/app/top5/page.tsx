import Md from '@/components/Md';
export const metadata = { title: 'En İyi 5 Ürün · Telekom Fırsat' };
export default function Page() {
  return (<><h1>En İyi 5 Ürün</h1><p className="sub">Ürün tanımı, farklılaşma, MVP planı ve riskler</p><Md file="top-5-business-models.md" /></>);
}
