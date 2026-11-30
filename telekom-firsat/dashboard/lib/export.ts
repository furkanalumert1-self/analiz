export function download(name: string, content: string, type: string) {
  const blob = new Blob([content], { type });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
export function toCsv(rows: Record<string, unknown>[]): string {
  if (!rows.length) return '';
  const cols = Object.keys(rows[0]);
  const esc = (v: unknown) => {
    const s = Array.isArray(v) ? v.join(' | ') : typeof v === 'object' && v !== null ? JSON.stringify(v) : String(v ?? '');
    return /[",\n;]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  return '﻿' + [cols.join(','), ...rows.map(r => cols.map(c => esc(r[c])).join(','))].join('\n');
}
export function exportBoth(base: string, rows: Record<string, unknown>[]) {
  return {
    csv: () => download(`${base}.csv`, toCsv(rows), 'text/csv;charset=utf-8'),
    json: () => download(`${base}.json`, JSON.stringify(rows, null, 1), 'application/json'),
  };
}
