// Adegan 3D profil. Tiap adegan mengembalikan fungsi gerak(t), t dalam detik, dan berulang mulus.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { TTFLoader } from 'three/addons/loaders/TTFLoader.js';
import { Font } from 'three/addons/loaders/FontLoader.js';

const W = { malam: '#1d1850', merah: '#ff4d6d', jingga: '#ff9f1c', kuning: '#ffd84d', biru: '#4cc2ff', ungu: '#8f6bff', putih: '#ffffff', merahmuda: '#ff8fc7' };
const font = new Font(await new TTFLoader().loadAsync('/fonts/BricolageGrotesque-ExtraBold.ttf'));
const TAU = Math.PI * 2;
const jepit = (x) => Math.min(1, Math.max(0, x));
const halus = (x) => { x = jepit(x); return x * x * (3 - 2 * x); };
const pegas = (x) => { x = jepit(x); return x === 0 || x === 1 ? x : 1 - Math.pow(2, -9 * x) * Math.cos(x * 9); };
const naikTurun = (t, a, b, c, d) => pegas((t - a) / (b - a)) * (1 - halus((t - c) / (d - c)));

const bahan = (warna, kasar = 0.38) => new THREE.MeshPhysicalMaterial({ color: warna, roughness: kasar, clearcoat: 0.5, clearcoatRoughness: 0.25 });
function jala(geo, warna, x = 0, y = 0, z = 0) {
  const m = new THREE.Mesh(geo, warna.isMaterial ? warna : bahan(warna));
  m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; return m;
}
const kotak = (w, h, d, warna, x, y, z, r = 0.1) => jala(new RoundedBoxGeometry(w, h, d, 5, Math.min(r, w / 2.01, h / 2.01, d / 2.01)), warna, x, y, z);
const bola = (r, warna, x, y, z) => jala(new THREE.SphereGeometry(r, 40, 28), warna, x, y, z);
const tabung = (r1, r2, h, warna, x, y, z) => jala(new THREE.CylinderGeometry(r1, r2, h, 56), warna, x, y, z);
const kumpul = (...isi) => { const g = new THREE.Group(); g.add(...isi); return g; };
function pahat(bentuk, tebal, warna, lis = 0.03) {
  const g = new THREE.ExtrudeGeometry(bentuk, { depth: tebal, bevelEnabled: lis > 0, bevelSize: lis, bevelThickness: lis, bevelSegments: 4, curveSegments: 14 });
  g.center(); return jala(g, warna);
}
function huruf(teks, tinggi, lebar, tebal, warna) {
  const m = pahat(font.generateShapes(teks, 1), tebal, warna, 0.012);
  m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox;
  const s = Math.min(tinggi / (b.max.y - b.min.y), lebar / (b.max.x - b.min.x)); m.scale.set(s, s, 1); return m;
}
function balon(w, h, warna) {
  const s = new THREE.Shape(), r = 0.32, x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + 0.35, y); s.lineTo(x + 0.2, y - 0.42); s.lineTo(x + 0.85, y);
  s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return pahat(s, 0.22, warna, 0.05);
}
function centang(warna, uk = 1) {
  const s = new THREE.Shape([[-.5, 0], [-.32, .18], [-.12, -.02], [.36, .46], [.54, .28], [-.12, -.38]].map(([x, y]) => new THREE.Vector2(x * uk, y * uk)));
  return pahat(s, 0.1, warna, 0.02);
}

const ADEGAN = {
  hero: { w: 1200, h: 460, T: 10, fps: 18, latar: W.malam, buat(sc, cam) {
    const kata = ['HISYAM', 'HAMZAH', 'PYTHON', 'DOCKER'];
    const warna = [W.merah, W.jingga, W.kuning, W.biru, W.ungu, W.merahmuda];
    const kubus = [...Array(6)].map((_, i) => {
      const g = kumpul(kotak(1.74, 1.74, 1.74, '#fff6e6', 0, 0, 0, 0.2));
      kata.forEach((k, j) => {
        const sisi = kumpul(kotak(1.46, 1.46, 0.08, warna[(i + j * 2) % 6], 0, 0, 0.86, 0.04));
        const h = huruf(k[i], 1.08, 1.16, 0.16, W.malam); h.position.z = 0.96; sisi.add(h);
        sisi.rotation.x = -j * Math.PI / 2; g.add(sisi);
      });
      g.position.x = (i - 2.5) * 1.98; sc.add(g); return g;
    });
    const jalan = (u) => new THREE.Vector3(7.05 * Math.cos(u * TAU), 0, 2.35 * Math.sin(u * TAU));
    const ular = [...Array(17)].map((_, i) => { const k = i === 0 ? 0.52 : 0.42 - i * 0.008; const b = kotak(k, k, k, i % 2 ? W.jingga : W.kuning, 0, 0, 0, 0.12); sc.add(b); return b; });
    [-1, 1].forEach((s) => ular[0].add(bola(0.075, '#15112f', s * 0.15, 0.12, 0.25)));
    const N = 14, umpan = [...Array(N)].map((_, i) => { const b = bola(0.13, i % 2 ? W.merah : W.biru); b.position.copy(jalan(i / N)).setY(-0.72); sc.add(b); return b; });
    return (t) => {
      kubus.forEach((g, i) => {
        let r = 0, y = 0;
        for (let k = 0; k < 4; k++) { const p = (t - (k * 2.5 + 1.35 + i * 0.1)) / 0.62; r += halus(p); if (p > 0 && p < 1) y = Math.sin(p * Math.PI) * 0.95; }
        g.rotation.x = r * Math.PI / 2; g.position.y = y; g.rotation.z = 0;
      });
      const u = t / 10;
      ular.forEach((b, i) => { const v = u - i * 0.0128, p = jalan(v), q = jalan(v + 0.004); b.position.set(p.x, -0.62 + Math.abs(Math.sin((u * 40 - i * 0.55) * Math.PI / 2)) * 0.1, p.z); b.rotation.y = Math.atan2(q.x - p.x, q.z - p.z); });
      umpan.forEach((b, i) => { const d = (((u - i / N) % 1) + 1) % 1; b.scale.setScalar(Math.max(0.001, pegas((d - 0.4) / 0.12) * 1)); });
      cam.position.set(Math.sin(u * TAU) * 2.0, 3.5 + Math.cos(u * TAU) * 0.4, 12.6); cam.lookAt(0, 0.16, 0);
    };
  } },
  kontrak: { latar: W.biru, buat(sc) {
    const doc = kumpul(kotak(2.3, 3, 0.16, W.putih, 0, 0, 0, 0.08), kotak(1.2, 0.24, 0.1, W.malam, -0.35, 1.08, 0.1, 0.05));
    const garis = [0.55, 0.2, -0.15, -0.5].map((y, i) => { const g = kotak(1.75, 0.13, 0.08, i === 3 ? W.merah : '#b9c6e8', 0, y, 0.1, 0.04); g.geometry.translate(0.875, 0, 0); g.position.x = -0.88; doc.add(g); return g; });
    const cap = kumpul(tabung(0.42, 0.42, 0.14, W.ungu)); cap.children[0].rotation.x = Math.PI / 2; const c = centang(W.putih, 0.5); c.position.z = 0.1; cap.add(c); cap.position.set(0.72, -1.1, 0.16); doc.add(cap);
    doc.position.set(-0.75, 0.62, 0); sc.add(doc);
    const kurva = [[0, .95], [.32, .88], [.5, .6], [.56, .1], [.72, -.28], [.86, -.42], [.86, -.52], [0, -.52]].map(([x, y]) => new THREE.Vector2(x, y));
    const lonceng = kumpul(jala(new THREE.LatheGeometry(kurva, 56), W.kuning), bola(0.2, W.jingga, 0, -0.6, 0), jala(new THREE.TorusGeometry(0.15, 0.055, 16, 32), W.jingga, 0, 1.02, 0));
    const poros = kumpul(lonceng); lonceng.position.y = -1; poros.position.set(1.75, 1.95, 0.5); sc.add(poros);
    const tanda = kumpul(bola(0.34, W.merah)); const tiga = ['3', '2', '1'].map((n) => { const h = huruf(n, 0.34, 0.3, 0.08, W.putih); h.position.z = 0.34; tanda.add(h); return h; }); tanda.position.set(2.4, 1.85, 0.95); sc.add(tanda);
    return (t) => {
      doc.rotation.set(-0.05, 0.42 + Math.sin(t / 4 * TAU) * 0.28, 0.03);
      garis.forEach((g, i) => { g.scale.x = Math.max(0.01, naikTurun(t, 0.15 + i * 0.16, 0.8 + i * 0.16, 3.6, 3.95)); });
      cap.scale.setScalar(Math.max(0.01, naikTurun(t, 1.4, 2, 3.6, 3.95)));
      poros.rotation.z = Math.sin(t / 4 * TAU * 6) * 0.3 * Math.pow(Math.sin((t % (4 / 3)) / (4 / 3) * Math.PI), 0.7);
      const f = t % (4 / 3), n = Math.floor(t / (4 / 3)); tiga.forEach((h, i) => { h.visible = i === n % 3; });
      tanda.scale.setScalar(0.75 + 0.35 * pegas(f / 0.4) - 0.1 * halus((f - 1) / 0.33));
    };
  } },
  petugas: { latar: W.kuning, buat(sc) {
    const hp = kumpul(kotak(1.9, 3.5, 0.24, W.malam, 0, 0, 0, 0.12), kotak(1.68, 3.2, 0.06, '#8adcff', 0, 0, 0.12, 0.03), tabung(0.24, 0.24, 0.08, W.putih, 0, -1.25, 0.16), kotak(0.5, 0.09, 0.05, W.malam, 0, 1.42, 0.16, 0.02));
    hp.children[2].rotation.x = Math.PI / 2;
    const orang = kumpul(bola(0.34, '#f0b78f', 0, 0.3, 0), jala(new THREE.CapsuleGeometry(0.38, 0.35, 12, 28), W.merah, 0, -0.42, 0), tabung(0.36, 0.37, 0.17, W.malam, 0, 0.55, 0), kotak(0.5, 0.05, 0.3, W.malam, 0, 0.47, 0.24, 0.02));
    orang.position.set(0, 0.05, 0.38); hp.add(orang);
    const sudut = kumpul(...[[-1, 1], [1, 1], [1, -1], [-1, -1]].flatMap(([a, b]) => [kotak(0.32, 0.07, 0.07, W.putih, a * 0.53, b * 0.92, 0, 0.03), kotak(0.07, 0.32, 0.07, W.putih, a * 0.66, b * 0.79, 0, 0.03)])); sudut.position.set(0, 0.05, 0.85); hp.add(sudut);
    hp.position.set(-0.9, 0.85, 0); sc.add(hp);
    const kilat = new THREE.PointLight('#ffffff', 0, 9); kilat.position.set(-0.6, 1.2, 2.2); sc.add(kilat);
    const jam = kumpul(tabung(0.72, 0.72, 0.22, W.putih), tabung(0.8, 0.8, 0.16, W.ungu, 0, -0.06, 0)); jam.rotation.x = Math.PI / 2;
    const jarum = kumpul(kotak(0.09, 0.54, 0.07, W.malam, 0, 0.22, 0, 0.03)), pendek = kumpul(kotak(0.11, 0.36, 0.07, W.merah, 0, 0.14, 0, 0.03));
    const jm = kumpul(jam, jarum, pendek); jarum.position.z = 0.17; pendek.position.z = 0.17; jm.position.set(1.75, 1.75, 0.3); sc.add(jm);
    const ok = kumpul(tabung(0.52, 0.52, 0.18, W.merah)); ok.children[0].rotation.x = Math.PI / 2; const c = centang(W.putih, 0.65); c.position.z = 0.14; ok.add(c); ok.position.set(1.6, -0.15, 0.9); sc.add(ok);
    return (t) => {
      hp.rotation.set(-0.04, 0.35 + Math.sin(t / 4 * TAU) * 0.3, 0); orang.position.y = 0.05 + Math.abs(Math.sin(t / 4 * TAU * 2)) * 0.12;
      sudut.scale.setScalar(1.22 - 0.22 * naikTurun(t, 0.4, 1.1, 3.3, 3.9)); kilat.intensity = 90 * Math.max(0, 1 - Math.abs(t - 1.5) / 0.16);
      ok.scale.setScalar(Math.max(0.01, naikTurun(t, 1.7, 2.3, 3.5, 3.9))); ok.rotation.y = (1 - pegas((t - 1.7) / 0.9)) * 3;
      jarum.rotation.z = -t / 4 * TAU * 2; pendek.rotation.z = -t / 4 * TAU; jm.rotation.y = -0.3 + Math.sin(t / 4 * TAU) * 0.15;
    };
  } },
  token: { latar: W.merah, buat(sc) {
    const m = kumpul(kotak(2.7, 2.9, 1, W.putih, 0, 0, 0, 0.24), kotak(2.15, 0.8, 0.12, W.malam, 0, 0.75, 0.48, 0.06));
    const rol = [...Array(4)].map((_, i) => { const g = new THREE.Group(); for (let k = 0; k < 10; k++) { const h = huruf(String((k * 7 + i * 3) % 10), 0.42, 0.34, 0.03, W.kuning); const s = kumpul(h); h.position.z = 0.78; s.rotation.x = -k * TAU / 10; g.add(s); h.userData.k = k; } g.position.set(-0.75 + i * 0.5, 0.75, -0.18); m.add(g); return g; });
    [0, 1, 2, 3, 4, 5].forEach((k) => m.add(kotak(0.5, 0.34, 0.16, k === 5 ? W.jingga : '#cfd6f2', -0.65 + (k % 3) * 0.65, -0.2 - Math.floor(k / 3) * 0.5, 0.52, 0.07)));
    const lampu = bola(0.1, W.merah, 1.02, -1.15, 0.5); m.add(lampu); m.position.set(-0.85, 0.55, 0); sc.add(m);
    const s = new THREE.Shape([[.25, 1.1], [-.6, -.12], [-.05, -.12], [-.25, -1.1], [.6, .22], [.05, .22]].map(([x, y]) => new THREE.Vector2(x, y)));
    const kilat = pahat(s, 0.3, W.kuning, 0.05); kilat.position.set(1.95, 0.05, 0.6); sc.add(kilat);
    const pesan = kumpul(balon(1.7, 0.95, W.biru)); const cc = centang(W.putih, 0.62); cc.position.set(-0.2, 0.05, 0.2); const c2 = centang(W.putih, 0.62); c2.position.set(0.15, 0.05, 0.2); pesan.add(cc, c2); pesan.position.set(1.6, 2.05, 0.4); sc.add(pesan);
    return (t) => {
      m.rotation.y = 0.38 + Math.sin(t / 4 * TAU) * 0.18;
      rol.forEach((g, i) => { g.rotation.x = halus((t - 0.2) / (1.3 + i * 0.3)) * TAU * (1 + (i % 2)); g.children.forEach((s, k) => { const a = Math.cos(g.rotation.x - k * TAU / 10); s.visible = a > 0.93; }); });
      kilat.rotation.y = t / 4 * TAU; kilat.position.y = 0.05 + Math.sin(t / 4 * TAU * 2) * 0.12;
      pesan.scale.setScalar(Math.max(0.01, naikTurun(t, 2, 2.6, 3.6, 3.95))); cc.scale.setScalar(Math.max(0.01, pegas((t - 2.4) / 0.4))); c2.scale.setScalar(Math.max(0.01, pegas((t - 2.65) / 0.4)));
    };
  } },
  jelantah: { latar: W.jingga, buat(sc) {
    // Jeriken berisi jelantah, tetesnya melompat keluar, pesawat berputar di atasnya
    const g = kumpul(kotak(1.9, 2.1, 1.15, W.biru, 0, 0, 0, 0.26), kotak(1.5, 0.45, 0.8, W.biru, 0, 1.08, 0, 0.18), tabung(0.27, 0.3, 0.34, W.biru, -0.48, 1.38, 0), kotak(1.96, 0.95, 1.21, W.putih, 0, -0.12, 0, 0.1));
    const gagang = jala(new THREE.TorusGeometry(0.36, 0.11, 18, 40, Math.PI), W.biru, 0.3, 1.25, 0); g.add(gagang);
    const merek = huruf('HG', 0.56, 1.1, 0.1, W.malam); merek.position.set(0, -0.12, 0.64); g.add(merek);
    g.position.set(-1.05, 0.02, 0); sc.add(g);
    const lekuk = [[0, .46], [.07, .3], [.19, .08], [.24, -.08], [.2, -.24], [.1, -.33], [0, -.35]].map(([x, y]) => new THREE.Vector2(x, y));
    const tetes = [...Array(5)].map(() => { const d = jala(new THREE.LatheGeometry(lekuk, 40), new THREE.MeshPhysicalMaterial({ color: W.kuning, roughness: 0.16, clearcoat: 1, side: THREE.DoubleSide })); sc.add(d); return d; });
    const badan = jala(new THREE.CapsuleGeometry(0.24, 1.15, 14, 32), W.putih); badan.rotation.z = Math.PI / 2;
    const pesawat = kumpul(badan, kotak(0.46, 0.08, 1.9, W.merah, 0, -0.03, 0, 0.04), kotak(0.26, 0.07, 0.8, W.merah, -0.66, 0.06, 0, 0.03), kotak(0.3, 0.5, 0.08, W.merah, -0.68, 0.3, 0, 0.03), kotak(0.16, 0.13, 0.36, W.malam, 0.58, 0.1, 0, 0.05));
    sc.add(pesawat);
    const b2 = kumpul(balon(1.45, 0.85, W.malam)), rp = huruf('Rp', 0.5, 0.85, 0.1, W.kuning); rp.position.set(0, 0.17, 0.2); b2.add(rp); b2.position.set(1.75, 0.3, 0.7); sc.add(b2);
    return (t) => {
      const u = t / 4;
      g.rotation.set(0, 0.32 + 0.22 * Math.sin(u * TAU), 0.035 * Math.sin(u * TAU * 2));
      tetes.forEach((d, i) => { const p = (u * 2 + i / 5) % 1; d.position.set(-1.45 + p * 2.3, 1.55 + Math.sin(p * Math.PI) * 0.95 - p * 2.1, 0.45 + p * 0.5); d.rotation.z = -Math.PI * 0.9 * halus(p) + 0.3; d.scale.setScalar(Math.max(0.01, Math.min(pegas(p / 0.2), 1 - halus((p - 0.82) / 0.18))) * 0.8); });
      const s = u * TAU, r = 1.9; pesawat.position.set(0.35 + r * Math.cos(s), 2.3 + 0.16 * Math.sin(s * 2), -0.3 + 0.85 * Math.sin(s));
      pesawat.rotation.set(0, Math.atan2(-0.85 * Math.cos(s), -r * Math.sin(s)), 0); pesawat.rotateX(0.28); pesawat.scale.setScalar(0.82);
      b2.scale.setScalar(Math.max(0.01, naikTurun(t, 1.5, 2.1, 3.6, 3.95))); b2.visible = b2.scale.x > 0.02;
    };
  } },
  wajah: { latar: W.ungu, buat(sc) {
    const kep = [['#ffd84d', 'senang'], ['#8adcff', 'netral'], ['#ff6b81', 'negatif']].map(([w, jenis], i) => {
      const g = kumpul(bola(0.92, w)); [-0.3, 0.3].forEach((x) => { const m = bola(0.12, W.malam, x, 0.2, 0.84); m.scale.y = 1.35; g.add(m); });
      let mulut; if (jenis === 'netral') { mulut = kotak(0.5, 0.085, 0.09, W.malam, 0, -0.26, 0.9, 0.04); } else { mulut = jala(new THREE.TorusGeometry(0.3, 0.05, 14, 32, Math.PI), W.malam, 0, jenis === 'senang' ? -0.12 : -0.44, 0.86); if (jenis === 'senang') mulut.rotation.z = Math.PI; } g.add(mulut);
      if (jenis === 'negatif') [-1, 1].forEach((s) => { const a = kotak(0.32, 0.075, 0.08, W.malam, s * 0.3, 0.47, 0.8, 0.03); a.rotation.z = s * 0.42; g.add(a); });
      g.position.set((i - 1) * 2.2, 0.3, 0); sc.add(g); return g;
    });
    const f = 1.12, bingkai = kumpul(...[[-1, 1], [1, 1], [1, -1], [-1, -1]].flatMap(([a, b]) => [kotak(0.62, 0.12, 0.12, W.putih, a * (f - 0.25), b * f, 0, 0.05), kotak(0.12, 0.62, 0.12, W.putih, a * f, b * (f - 0.25), 0, 0.05)])); bingkai.position.set(0, 0.3, 1.1); sc.add(bingkai);
    const miring = [0.5, -0.45, 0.4];
    return (t, L) => {
      const s = 4 / 3, n = Math.floor(t / s) % 3, p = (t % s) / s, pindah = halus((p - 0.72) / 0.28), tuju = (n + 1) % 3;
      bingkai.position.x = ((n - 1) * (1 - pindah) + (tuju - 1) * pindah) * 2.08; bingkai.scale.setScalar(1 + 0.16 * Math.sin(pindah * Math.PI));
      kep.forEach((g, i) => { const d = i === n ? Math.sin(jepit(p / 0.72) * Math.PI) : 0; g.rotation.z = miring[i] * d; g.rotation.y = 0.5 * Math.sin((t / 4 + i / 3) * TAU) * (1 - d); g.position.y = 0.3 + d * 0.22; });
      L.matahari.intensity = 2.6 - 1.5 * (n === 1 ? Math.sin(p * Math.PI) : 0);
    };
  } },
  tangga: { latar: W.merahmuda, buat(sc) {
    const w = [W.jingga, W.ungu, W.biru, W.kuning], g = new THREE.Group();
    w.forEach((c, i) => { const h = 0.7 + i * 0.62; g.add(kotak(1.2, h, 1.6, c, (i - 1.5) * 1.24, -1.05 + h / 2, 0, 0.1)); });
    const tiang = tabung(0.05, 0.05, 1.3, W.putih, 2.2, 2.1, -0.45); const bs = new THREE.PlaneGeometry(0.95, 0.58, 24, 1); const bd = jala(bs, new THREE.MeshPhysicalMaterial({ color: W.merah, side: THREE.DoubleSide, roughness: 0.5 }), 2.7, 2.42, -0.45); g.add(tiang, bd);
    const dadu = kotak(0.72, 0.72, 0.72, W.putih, 0, 0, 0, 0.12); [0, 1, 2, 3].forEach((k) => { const s = new THREE.Group(), h = huruf('H', 0.42, 0.42, 0.08, W.malam); h.position.z = 0.36; s.add(h); s.rotation.z = 0; s.rotation.y = k * Math.PI / 2; dadu.add(s); }); g.add(dadu); g.position.y = -0.05; sc.add(g);
    const at = (i) => [(i - 1.5) * 1.24, -1.05 + 0.7 + i * 0.62 + 0.36];
    return (t) => {
      const u = t / 4 * 5, i = Math.min(4, Math.floor(u)), p = halus((u - i - 0.25) / 0.7);
      const a = at(Math.min(i, 3)), b = i < 3 ? at(i + 1) : at(3);
      if (i < 3) { dadu.position.set(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p + Math.sin(p * Math.PI) * 0.75, 0.15); dadu.rotation.set(0, p * Math.PI / 2, 0); dadu.scale.setScalar(1); }
      else if (i === 3) { dadu.position.set(a[0], a[1] + Math.sin(p * Math.PI) * 0.6, 0.15); dadu.rotation.set(0, p * TAU, 0); dadu.scale.setScalar(1); }
      else { const q = u - 4; const turun = q > 0.5, z = turun ? at(0) : at(3); dadu.position.set(z[0], z[1], 0.15); dadu.rotation.set(0, 0, 0); dadu.scale.setScalar(Math.max(0.01, turun ? pegas((q - 0.5) / 0.5) : 1 - halus(q / 0.45))); }
      const ps = bs.attributes.position; for (let k = 0; k < ps.count; k++) { const x = ps.getX(k) + 0.475; ps.setZ(k, Math.sin(x * 5 - t / 4 * TAU * 4) * 0.13 * x); } ps.needsUpdate = true; bs.computeVertexNormals();
      g.rotation.y = -0.38 + Math.sin(t / 4 * TAU) * 0.14;
    };
  } },
};

// Tombol 3D dengan latar tembus pandang; tiap tombol ditekan bergiliran.
const tombol = (tulisan, warna, urut) => ({ w: 400, h: 150, latar: null, lantai: -9, buat(sc, cam) {
  const alas = kotak(5.3, 1.5, 0.7, W.malam, 0, -0.16, -0.35, 0.3), g = kumpul(kotak(5.1, 1.34, 0.7, warna, 0, 0, 0, 0.3));
  const h = huruf(tulisan, tulisan === 'CV' ? 0.66 : 0.72, 3.9, 0.14, W.malam); h.position.z = 0.42; g.add(h); sc.add(alas, g);
  cam.position.set(0, 0.9, 5.05); cam.lookAt(0, -0.02, 0);
  return (t) => {
    const p = (((t - urut * 0.35) % 4) + 4) % 4, tekan = Math.sin(jepit(p / 0.45) * Math.PI), putar = halus((p - 0.45) / 0.9);
    g.position.z = 0.2 - tekan * 0.35; g.rotation.x = putar * TAU; g.position.y = Math.sin(jepit((p - 0.45) / 0.9) * Math.PI) * 0.12;
    g.scale.setScalar(1 - Math.sin(jepit((p - 0.45) / 0.9) * Math.PI) * 0.22); g.rotation.y = Math.sin(t / 4 * TAU) * 0.1;
  };
} });
ADEGAN['tombol-portofolio'] = tombol('Portofolio', W.kuning, 0);
ADEGAN['tombol-cv'] = tombol('CV', W.merahmuda, 1);
ADEGAN['tombol-linkedin'] = tombol('LinkedIn', W.biru, 2);
ADEGAN['tombol-email'] = tombol('Email', W.jingga, 3);

ADEGAN.surat = { w: 1200, h: 440, latar: W.malam, buat(sc, cam) {
  const kata = kumpul(); [['AYO', W.kuning, 1.12], ['NGOBROL', W.merahmuda, -0.22]].forEach(([k, w, y]) => {
    let x = 0; [...k].forEach((c, i) => { const h = huruf(c, 0.98, 1.1, 0.34, w); h.geometry.computeBoundingBox(); const b = h.geometry.boundingBox, l = (b.max.x - b.min.x) * h.scale.x; const g = kumpul(h); g.position.set(x + l / 2, y, 0); g.userData = { y, i: i + (y < 0 ? 3 : 0) }; x += l + 0.1; kata.add(g); });
  }); kata.position.set(-5.6, 0.1, 0); sc.add(kata);
  const kp = new THREE.Shape(); kp.moveTo(-0.85, -0.75); kp.lineTo(0.85, -0.75); kp.lineTo(0.85, 0.2); kp.absarc(0, 0.2, 0.85, 0, Math.PI); kp.closePath();
  const badan = pahat(kp, 2.3, W.merah, 0.06); badan.rotation.y = -Math.PI / 2;
  const mulut = pahat(kp, 0.05, W.malam, 0); mulut.scale.set(0.84, 0.84, 1); mulut.rotation.y = -Math.PI / 2; mulut.position.x = -1.21;
  const tiang = kotak(0.36, 1.7, 0.36, W.jingga, 0, -1.45, 0, 0.06), bendera = kumpul(kotak(0.13, 1.0, 0.1, W.kuning, 0, 0.5, 0, 0.04), kotak(0.55, 0.36, 0.1, W.kuning, 0.22, 0.86, 0, 0.04)); bendera.position.set(0.35, 0.05, 0.98);
  const kotakSurat = kumpul(badan, mulut, tiang, bendera); kotakSurat.position.set(4.35, 0.75, 0); kotakSurat.rotation.y = 0.5; sc.add(kotakSurat);
  const amplop = [0, 1, 2].map((i) => { const l = new THREE.Shape([[-.56, .36], [0, -.08], [.56, .36]].map(([x, y]) => new THREE.Vector2(x, y))); const f = pahat(l, 0.03, ['#ffd84d', '#4cc2ff', '#ff8fc7'][i], 0.01); f.position.set(0, 0.13, 0.07); const g = kumpul(kotak(1.16, 0.76, 0.1, W.putih, 0, 0, 0, 0.04), f, bola(0.09, W.merah, 0, -0.06, 0.1)); sc.add(g); return g; });
  return (t) => {
    kata.children.forEach((g) => { const p = (t / 4 - g.userData.i * 0.055 + 1) % 1, l = Math.sin(jepit(p / 0.2) * Math.PI); g.position.y = g.userData.y + l * 0.35; g.rotation.y = halus(p / 0.24) * TAU; });
    amplop.forEach((g, i) => { const p = (t / 4 + i / 3) % 1, u = halus(p / 0.86); g.position.set(0.95 + u * 2.4, 0.15 + Math.sin(u * Math.PI) * 1.75 + u * 0.7, 1.3 - u * 1.15 ); g.rotation.set(0, u * TAU, 0.35 - u * 0.5); g.scale.setScalar(Math.max(0.01, pegas(p / 0.14) * (1 - halus((p - 0.74) / 0.12)) * 0.92)); });
    const q = (t / 4 * 3) % 1; bendera.rotation.z = -1.35 * (1 - pegas((q - 0.55) / 0.3)) * (q > 0.55 ? 1 : halus(q / 0.4)); const d = Math.sin(jepit((q - 0.5) / 0.3) * Math.PI) * 0.06; kotakSurat.scale.set(1 + d, 1 - d, 1 + d);
    cam.position.set(Math.sin(t / 4 * TAU) * 0.7, 2.2, 11.6); cam.lookAt(0, 0.55, 0);
  };
} };

ADEGAN.avatar = { w: 1000, h: 1000, T: 1, fps: 1, latar: W.ungu, lantai: -1.12, buat(sc, cam) {
  const g = kumpul(kotak(2, 2, 2, '#fff6e6', 0, 0, 0, 0.24));
  [[0, 0, W.kuning, 'H'], [0, Math.PI / 2, W.merah, 'M'], [-Math.PI / 2, 0, W.biru, '']].forEach(([rx, ry, w, k]) => { const s = kumpul(kotak(1.68, 1.68, 0.08, w, 0, 0, 0.99, 0.04)); if (k) { const h = huruf(k, 1.24, 1.32, 0.2, W.malam); h.position.z = 1.1; s.add(h); } s.rotation.set(rx, ry, 0); g.add(s); });
  g.rotation.y = -0.5; sc.add(g); cam.position.set(0, 3.2, 8.2); cam.lookAt(0, -0.02, 0); return () => {};
} };

window.siapkan = (nama) => {
  const a = { w: 720, h: 460, T: 4, fps: 18, ...ADEGAN[nama] };
  document.querySelector('canvas')?.remove();
  const r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); r.setPixelRatio(1); r.setSize(a.w, a.h); document.body.append(r.domElement);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.NoToneMapping;
  const sc = new THREE.Scene(); if (a.latar) sc.background = new THREE.Color(a.latar);
  sc.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), 0.04).texture; sc.environmentIntensity = 0.55;
  const cam = new THREE.PerspectiveCamera(28, a.w / a.h, 0.1, 80); cam.position.set(0, 2.1, 9.9); cam.lookAt(0, 0.72, 0);
  const matahari = new THREE.DirectionalLight('#fff', 2.6); matahari.position.set(-4.5, 9, 7); matahari.castShadow = true; matahari.shadow.mapSize.set(2048, 2048); matahari.shadow.radius = 7; matahari.shadow.normalBias = 0.03;
  Object.assign(matahari.shadow.camera, { left: -10, right: 10, top: 8, bottom: -6 }); sc.add(matahari);
  // lantai hanya menangkap bayangan supaya warna latar tetap rata
  const lantai = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.ShadowMaterial({ opacity: 0.26 })); lantai.rotation.x = -Math.PI / 2; lantai.position.y = a.lantai ?? (nama === 'hero' ? -0.88 : -1.1); lantai.receiveShadow = true; sc.add(lantai);
  const gerak = a.buat(sc, cam);
  window.bingkai = (i) => { gerak(i / a.fps, { matahari }); r.render(sc, cam); return r.domElement.toDataURL(a.latar && nama !== 'avatar' ? 'image/jpeg' : 'image/png', 0.95); };
  return { jumlah: a.T * a.fps, fps: a.fps };
};
window.siap = true;
