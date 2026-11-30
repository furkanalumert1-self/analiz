import './globals.css';
import Nav from '@/components/Nav';
import type { Metadata } from 'next';
export const metadata: Metadata = {
  title: 'Telekom Fırsat Araştırması',
  description: 'VoIP ve telekomünikasyon yazılım fırsatları — Türkiye pazar araştırması',
  robots: { index: false, follow: false },
};
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="tr">
      <body>
        <Nav />
        <main className="main">{children}</main>
      </body>
    </html>
  );
}
