import Md from '@/components/Md';
export const metadata = { title: 'Kaynaklar · Telekom Fırsat' };
export default function Page() {
  return (<><h1>Kaynaklar</h1><p className="sub">Tüm bağlantılar yeni sekmede açılır</p>
    <h2>Araştırma sınırlamaları</h2><Md file="research-limitations.md" />
    <h2>Kaynak listesi</h2><Md file="sources.md" /></>);
}
