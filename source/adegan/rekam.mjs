// Merekam adegan menjadi urutan gambar. Pemakaian: node rekam.mjs <alamat> <folder> <adegan> [langkah]
import { chromium } from 'playwright-core';
import fs from 'node:fs';
const [alamat, folder, nama, langkah = '1'] = process.argv.slice(2);
const b = await chromium.launch({ channel: 'chrome' });
const p = await b.newPage(); p.on('pageerror', (e) => console.log(nama, String(e)));
await p.goto(alamat); await p.waitForFunction('window.siap', null, { timeout: 20000 });
const { jumlah } = await p.evaluate((n) => window.siapkan(n), nama);
fs.mkdirSync(`${folder}/${nama}`, { recursive: true });
for (let i = 0; i < jumlah; i += +langkah) { const d = await p.evaluate((k) => window.bingkai(k), i); fs.writeFileSync(`${folder}/${nama}/${String(i).padStart(3, '0')}.${d.slice(11, 14) === 'png' ? 'png' : 'jpg'}`, Buffer.from(d.split(',')[1], 'base64')); }
console.log(nama, jumlah); await b.close();
