import ProductsExplorer from '@/components/ProductsExplorer';
import { products, turkey } from '@/lib/data';
export const metadata = { title: 'Global Ürün Veritabanı · Telekom Fırsat' };
export default function Page() {
  return (<><h1>Global Ürün Veritabanı</h1><p className="sub">{products.length} ürün · ABD, Kanada ve Avrupa ağırlıklı · "bilinmiyor" = doğrulanamadı</p>
    <ProductsExplorer products={products} cats={turkey.kategoriler} /></>);
}
