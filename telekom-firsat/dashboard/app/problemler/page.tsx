import Md from '@/components/Md';
export const metadata = { title: 'Problem ve Pazar Boşluğu Analizi · Telekom Fırsat' };
export default function Page() {
  return (<><h1>Problem ve Pazar Boşluğu Analizi</h1><p className="sub">Reddit (392 gönderi), G2 (120 yorum) ve web araştırmasından çıkan problemler</p><Md file="problem-discovery.md" /></>);
}
