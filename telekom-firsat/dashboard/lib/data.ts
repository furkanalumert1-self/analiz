import fs from 'fs';
import path from 'path';
import productsJson from '@/data/products.json';
import oppJson from '@/data/opportunities.json';
import turkeyJson from '@/data/turkey.json';

export type Product = {
  id: number; sirket: string; urun: string; web: string; kurulus_yili: string; merkez_ulke: string; kategori: string;
  kategori_ad: string; problem: string; hedef_musteri: string; ozellikler: string; fiyat_modeli: string; aylik_fiyat: string;
  yatirim: string; api: string; farklilasma: string; kaynaklar: string[]; kanit: string; tr_durumu: string; arastirma_tarihi: string;
};
export type Opportunity = {
  id: string; sira: number; ad: string; ozet: string; problem: string; kategori: string; global_ornekler: string[]; global_web: string[];
  tr_rakipler: string; tr_bosluk: string; rekabet_sinifi: number; hedef: string; karar_verici: string[]; fiyat: string; mvp_sure: string;
  teknik_zorluk: string; satis_zorlugu: string; entegrasyon: string; riskler: string[]; puan: Record<string, number>; skor: number; kanit: string;
};
export type Customer = { urun_id: string; sirket: string; web: string; sektor: string; sehir: string; buyukluk: string; neden: string; karar_verici: string };

export const products = productsJson as Product[];
export const opp = oppJson as { meta: { tarih: string; agirliklar: Record<string, number>; kriterler: Record<string, string> }; firsatlar: Opportunity[] };
export const turkey = turkeyJson as {
  oyuncular: { ad: string; web: string; tur: string; alanlar: string[]; not_: string; kaynak: string[] }[];
  harita: { kategori: string; ad: string; sinif: number; yerli: string[]; yabanci: string[]; yorum: string }[];
  kategoriler: Record<string, string>;
};
export const SINIF: Record<number, string> = {
  1: 'Doğrudan rakip tespit edilemedi', 2: 'Sınırlı sayıda rakip', 3: 'Yabancı ürün var, pahalı/yerelleştirilmemiş',
  4: 'Yerli çözüm var, önemli özellikler eksik', 5: 'Rekabet yüksek', 6: 'Talep/rekabet doğrulanamadı',
};

export function loadCustomers(): Customer[] | null {
  if (process.env.INCLUDE_PRIVATE !== '1') return null;
  const f = path.join(process.cwd(), 'data', 'private', 'customers.json');
  if (!fs.existsSync(f)) return null;
  return JSON.parse(fs.readFileSync(f, 'utf-8'));
}
