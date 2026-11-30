import { renderMd } from '@/lib/md';
export default function Md({ file, dropTitle = true }: { file: string; dropTitle?: boolean }) {
  return <article className="prose" dangerouslySetInnerHTML={{ __html: renderMd(file, { dropTitle }) }} />;
}
