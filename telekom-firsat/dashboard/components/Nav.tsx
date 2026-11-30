'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useState } from 'react';
const ITEMS = [
  ['/', 'Yönetici Özeti'], ['/urunler/', 'Global Ürün Veritabanı'], ['/turkiye/', 'Türkiye Rekabet Haritası'],
  ['/problemler/', 'Problem ve Pazar Boşluğu'], ['/firsatlar/', 'En İyi 20 Fırsat'], ['/top5/', 'En İyi 5 Ürün'],
  ['/mimari/', 'Teknik Mimari ve MVP'], ['/gelir/', 'Fiyatlandırma ve Gelir'], ['/musteriler/', 'Potansiyel Müşteriler'],
  ['/satis/', 'Satış Stratejileri'], ['/regulasyon/', 'Regülasyon ve Riskler'], ['/kaynaklar/', 'Kaynaklar'],
];
export default function Nav() {
  const p = usePathname();
  const [open, setOpen] = useState(false);
  return (
    <aside className={`sidebar ${open ? 'open' : ''}`}>
      <div className="brand">
        <span className="logo">◆</span>
        <div><strong>Telekom Fırsat</strong><small>Araştırma · Kasım 2026</small></div>
        <button className="menu-btn" aria-label="Menü" onClick={() => setOpen(!open)}>☰</button>
      </div>
      <nav onClick={() => setOpen(false)}>
        {ITEMS.map(([href, label], i) => (
          <Link key={href} href={href} className={p === href ? 'active' : ''}>
            <span className="num">{String(i + 1).padStart(2, '0')}</span>{label}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
