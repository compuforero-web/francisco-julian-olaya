#!/usr/bin/env node
// Verificación de la animación orgánica (orden 013) sobre el módulo compilado de 07-animacion/src/movimiento.ts
// y los datos de escenas_e05.props.json. Uso: node verificar_movimiento.mjs --mov movimiento.js --props escenas_e05.props.json
// Controles: límites de deformación, continuidad entre fotogramas, determinismo, anclajes (pies, cuello, pivote de llama),
// continuidad entre tiras adyacentes, duración 114+48+36+48 = 246 f y que el fondo cubra el cuadro con cámara y zoom.
// Salida 0 si todo pasa; 1 si algo falla.
import {pathToFileURL} from 'node:url';
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : null; };
const M = await import(pathToFileURL(resolve(arg('--mov'))).href);
const props = JSON.parse(readFileSync(arg('--props'), 'utf8'));
const {LIM} = M;
let fallos = 0, total = 0;
const chk = (nombre, ok, detalle = '') => { total++; if (!ok) fallos++; console.log((ok ? 'OK    ' : 'FALLA ') + nombre + (detalle ? ' · ' + detalle : '')); };
const T = Array.from({length: 246}, (_, f) => f / 24);
const maxAbs = (a) => a.reduce((m, x) => Math.max(m, Math.abs(x)), 0);
const maxDelta = (a) => a.slice(1).reduce((m, x, i) => Math.max(m, Math.abs(x - a[i])), 0);
const Ys = Array.from({length: 97}, (_, i) => i / 96);

// 1. límites de deformación
const cb = T.flatMap((t) => Ys.map((y) => M.cuerpoB(y, t)));
chk('cuerpo B: balanceo ≤ límite', maxAbs(cb.map((d) => d.dx)) <= LIM.swayFrac, `máx ${maxAbs(cb.map((d) => d.dx)).toFixed(5)} ≤ ${LIM.swayFrac}`);
chk('cuerpo B: elevación ≤ límite', maxAbs(cb.map((d) => d.dy)) <= LIM.dyFrac, `máx ${maxAbs(cb.map((d) => d.dy)).toFixed(5)}`);
chk('cuerpo B: ensanchamiento del tórax ≤ ±0,8 %', maxAbs(cb.map((d) => d.sx - 1)) <= LIM.sxDelta, `máx ${maxAbs(cb.map((d) => d.sx - 1)).toFixed(5)}`);
const bd = T.flatMap((t) => Ys.map((y) => M.baseD(y, t)));
chk('base D: elevación y ensanchamiento ≤ límite', maxAbs(bd.map((d) => d.dy)) <= LIM.dyFrac && maxAbs(bd.map((d) => d.sx - 1)) <= LIM.sxDelta);
const cab = T.map((t) => M.cabezaD(t));
chk('cabeza D: giro ≤ 0,40°', maxAbs(cab.map((d) => d.rotDeg)) <= LIM.headRotDeg, `máx ${maxAbs(cab.map((d) => d.rotDeg)).toFixed(3)}°`);
chk('cabeza D: desplazamiento ≤ límite', maxAbs(cab.flatMap((d) => [d.dx, d.dy])) <= LIM.dyFrac);
const mn = T.map((t) => M.manosE(t));
chk('manos E: elevación y escala ≤ límite', maxAbs(mn.map((d) => d.dy)) <= LIM.dyFrac && maxAbs(mn.map((d) => d.sx - 1)) <= LIM.sxDelta);
const ll = [1, 5].flatMap((s) => T.map((t) => M.llama(t, s)));
chk('llama: inclinación ≤ 4°', maxAbs(ll.map((d) => d.skewDeg)) <= LIM.llamaSkewDeg, `máx ${maxAbs(ll.map((d) => d.skewDeg)).toFixed(2)}°`);
chk('llama: alto ±8 %', maxAbs(ll.map((d) => d.sy - 1)) <= LIM.llamaScaleY, `máx ${maxAbs(ll.map((d) => d.sy - 1)).toFixed(3)}`);
chk('llama: luz local 1 ± 0,12', maxAbs(ll.map((d) => d.glow - 1)) <= LIM.glowDelta, `máx ${maxAbs(ll.map((d) => d.glow - 1)).toFixed(3)}`);
const cm = [1, 2, 3, 4].flatMap((s) => T.map((t) => M.camara(t, s)));
chk('cámara: deriva ≤ 14 px (x) y ≤ 6 px (y)', maxAbs(cm.map((d) => d.x)) <= LIM.camPx && maxAbs(cm.map((d) => d.y)) <= 6, `máx ${maxAbs(cm.map((d) => d.x)).toFixed(1)} · ${maxAbs(cm.map((d) => d.y)).toFixed(1)} px`);

// 2. continuidad entre fotogramas
chk('llama: salto del alto entre fotogramas ≤ 0,045', maxDelta(ll.slice(0, 246).map((d) => d.sy)) <= LIM.llamaDeltaFrame && maxDelta(ll.slice(246).map((d) => d.sy)) <= LIM.llamaDeltaFrame, `máx ${maxDelta(ll.slice(0, 246).map((d) => d.sy)).toFixed(4)}`);
chk('cabeza: salto de giro entre fotogramas ≤ 0,08°', maxDelta(cab.map((d) => d.rotDeg)) <= 0.08, `máx ${maxDelta(cab.map((d) => d.rotDeg)).toFixed(4)}°`);
chk('cuerpo: salto del balanceo entre fotogramas ≤ 0,0010', maxDelta(T.map((t) => M.cuerpoB(0.2, t).dx)) <= 0.0010);
chk('cámara: salto entre fotogramas ≤ 1,5 px', maxDelta(cm.slice(0, 246).map((d) => d.x)) <= 1.5);

// 3. determinismo (misma entrada, misma salida; independiente del orden de evaluación)
const orden = [...T].reverse().map((t) => M.llama(t, 1)).reverse();
const igual = T.every((t, i) => JSON.stringify(M.llama(t, 1)) === JSON.stringify(orden[i]) && JSON.stringify(M.cuerpoB(0.3, t)) === JSON.stringify(M.cuerpoB(0.3, t)) && JSON.stringify(M.cabezaD(t)) === JSON.stringify(M.cabezaD(t)));
chk('determinismo: mismo resultado en dos evaluaciones y en orden inverso', igual);
chk('determinismo: la entrada fija la salida (t = 3 s repetido 5 veces)', new Set(Array.from({length: 5}, () => JSON.stringify([M.llama(3, 1), M.camara(3, 2), M.cuerpoB(0.4, 3)]))).size === 1);

// 4. anclajes
chk('anclaje: pies de B (y ≥ 0,93) inmóviles en todos los fotogramas', T.every((t) => [0.93, 0.95, 0.97, 1].every((y) => { const d = M.cuerpoB(y, t); return Math.abs(d.dx) < 1e-9 && Math.abs(d.dy) < 1e-6 && Math.abs(d.sx - 1) < 1e-6; })));
chk('anclaje: base de D por encima del cuello (y ≤ 0,62) inmóvil', T.every((t) => [0, 0.3, 0.5, 0.62].every((y) => { const d = M.baseD(y, t); return Math.abs(d.dx) < 1e-9 && Math.abs(d.dy) < 1e-9 && Math.abs(d.sx - 1) < 1e-3; })));
chk('anclaje: pivote del cuello dentro de la franja de fundido de la cabeza', M.D_PIVOTE.y >= M.D_CORTE.base && M.D_PIVOTE.y <= M.D_CORTE.fin && M.D_CORTE.base < M.D_CORTE.fin);
const lm = props.escenas_013.P07.llama;
chk('anclaje: pivote de la llama en la base (y ≥ 0,9) y centrado', lm.pivote_frac[1] >= 0.9 && Math.abs(lm.pivote_frac[0] - 0.5) < 0.05);

// 5. continuidad entre tiras adyacentes (malla de 48 tiras, ancho de capa de 525 px)
const W0 = 525; let dmax = 0;
for (const t of T) for (let i = 0; i < 47; i++) { const a = M.cuerpoB((i + 0.5) / 48, t), b = M.cuerpoB((i + 1.5) / 48, t); dmax = Math.max(dmax, Math.abs(a.dx - b.dx) * W0, Math.abs(a.dy - b.dy) * W0, Math.abs(a.sx - b.sx) * W0 / 2); }
chk('malla: diferencia entre tiras contiguas < 0,35 px (sin escalones ni costuras)', dmax < 0.35, `máx ${dmax.toFixed(3)} px`);

// 6. duración, planos y cobertura del fondo
const esc = props.escenas_013;
const dur = ['P07', 'P09a', 'P09b', 'P10'].map((k) => esc[k].fotogramas);
chk('duración 114 + 48 + 36 + 48 = 246 f (10,25 s)', JSON.stringify(dur) === '[114,48,36,48]' && dur.reduce((a, b) => a + b, 0) === 246, dur.join('+'));
chk('P09: 48 + 36 = 84 f como el plano original', esc.P09a.fotogramas + esc.P09b.fotogramas === 84);
let cubre = true, detalle = '';
for (const k of Object.keys(esc)) {
  const e = esc[k], l1 = e.capas.find((c) => c.id === 'R-E05-L1');
  for (let f = 0; f < e.fotogramas; f += 3) {
    const t = f / 24, z = e.zoom[0] + (e.zoom[1] - e.zoom[0]) * (f / (e.fotogramas - 1));
    const c = M.camara(t, e.semilla_cam), w = l1.cubre_px * z, h = w / l1.aspecto;
    const cx = 960 + (l1.anclaje[0] / 100 * 1920 - 960) * z + c.x * l1.parallax, cy = 540 + (l1.anclaje[1] / 100 * 1080 - 540) * z + c.y * l1.parallax;
    if (cx - w / 2 > 0 || cx + w / 2 < 1920 || cy - h / 2 > 0 || cy + h / 2 < 1080) { cubre = false; detalle = `${k} f${f}`; }
  }
}
chk('sin recortes: el fondo L1 cubre todo el cuadro con zoom y cámara en todos los planos', cubre, detalle);
chk('sin parpadeo global: ninguna escena 013 usa el modo de brillo global', Object.values(esc).every((e) => e.llama === null || e.llama.semilla >= 1));
console.log(`\nRESUMEN movimiento: ${total - fallos} pasaron, ${fallos} fallaron`);
process.exit(fallos ? 1 : 0);
