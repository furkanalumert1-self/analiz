import fs from 'fs';
import path from 'path';
import { marked } from 'marked';

export function renderMd(file: string, opts: { dropTitle?: boolean } = {}): string {
  const p = path.join(process.cwd(), '..', 'research', file);
  let src = fs.readFileSync(p, 'utf-8');
  if (opts.dropTitle) src = src.replace(/^# .*\n/, '');
  const html = marked.parse(src, { async: false, gfm: true }) as string;
  return html.replace(/<a href="(https?:[^"]+)"/g, '<a href="$1" target="_blank" rel="noopener noreferrer"')
             .replace(/<table>/g, '<div class="table-wrap"><table>').replace(/<\/table>/g, '</table></div>');
}
