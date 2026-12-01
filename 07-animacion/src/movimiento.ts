// Movimiento orgánico determinista de la orden 013. Funciones puras de (posición, tiempo en s): sin Math.random,
// sin estado; el mismo fotograma da siempre el mismo resultado. Los desplazamientos se expresan como fracción del
// ANCHO de la capa para que no dependan de la escala. LIM fija los límites de deformación que verifica
// tools/animacion/verificar_movimiento.mjs.
export const LIM = {
  swayFrac: 0.0050,      // balanceo lateral máximo del cuerpo (fracción del ancho)
  dyFrac: 0.0040,        // elevación máxima de hombros / cabeza
  sxDelta: 0.0080,       // ensanchamiento máximo del tórax (1 ± 0,008)
  headRotDeg: 0.40,      // giro máximo de la cabeza (rígida: sombrero, ojos y nariz no se deforman)
  llamaSkewDeg: 4.0,     // inclinación máxima de la llama
  llamaScaleY: 0.08,     // variación máxima del alto de la llama
  llamaDeltaFrame: 0.045, // salto máximo entre fotogramas consecutivos (continuidad)
  glowDelta: 0.12,       // variación máxima de la luz local
  camPx: 14,             // desplazamiento máximo de cámara (px a 1080p, antes de paralaje)
};

export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const smooth = (a: number, b: number, x: number) => { const s = clamp((x - a) / (b - a)); return s * s * (3 - 2 * s); };
export const bump = (y: number, c: number, w: number) => Math.exp(-(((y - c) / w) ** 2));
const TAU = 2 * Math.PI;

// ruido suave de banda limitada (suma de senos con fases fijas por semilla), rango ≈ [-1, 1]
export const ruido = (t: number, semilla: number, frecs: number[] = [0.7, 1.3, 2.9], pesos: number[] = [0.5, 0.3, 0.2]) =>
  frecs.reduce((a, f, i) => a + pesos[i] * Math.sin(TAU * f * t + semilla * 1.7 + i * 2.1), 0);
export const ruidoLlama = (t: number, semilla: number) => ruido(t, semilla, [2.2, 3.7, 5.6], [0.5, 0.33, 0.17]);

const resp = (t: number) => Math.sin(TAU * t / 3.7 - 0.6);   // respiración ≈ 16 ciclos por minuto

// P07 · R-C01-B (cuerpo completo, y = fracción de altura de la imagen; pies en y ≈ 0,97)
export const cuerpoB = (y: number, t: number) => {
  const peso = smooth(0.93, 0.18, y);                          // 0 en los pies (estables), 1 en la cabeza
  const r = resp(t);
  return {dx: (Math.sin(TAU * t / 5.4) * 0.0042 + 0.0006 * r) * peso,
          dy: -0.0030 * r * bump(y, 0.24, 0.14),
          sx: 1 + 0.0065 * r * bump(y, 0.30, 0.10)};
};

// P09a · R-C01-D: base (hombros y pecho) — la cabeza es una capa aparte que no se deforma
export const baseD = (y: number, t: number) => {
  const a = smooth(0.62, 0.80, y), r = resp(t);
  return {dx: 0.0015 * Math.sin(TAU * t / 6.1) * a, dy: -0.0030 * r * a * bump(y, 0.88, 0.22), sx: 1 + 0.0070 * r * bump(y, 0.88, 0.16)};
};
export const cabezaD = (t: number) => ({
  rotDeg: 0.26 * Math.sin(TAU * t / 6.3 + 0.5) + 0.07 * Math.sin(TAU * t / 2.3),
  dx: 0.0008 * Math.sin(TAU * t / 6.3 + 1.1),
  dy: -0.0010 * resp(t),
});
export const D_PIVOTE = {x: 0.62, y: 0.62};      // base del cuello, fracción de R-C01-D
export const D_CORTE = {base: 0.58, fin: 0.68};   // la capa de la cabeza se funde hacia abajo entre estas alturas

// P09b · R-C01-E (manos y mangas): solo respiración de mangas; los dedos permanecen quietos
export const manosE = (t: number) => ({dy: -0.0022 * resp(t), sx: 1 + 0.0040 * resp(t)});

// llama separada de la vela
export const llama = (t: number, semilla = 1) => {
  const n1 = ruidoLlama(t, semilla), n2 = ruidoLlama(t, semilla + 3), n3 = ruidoLlama(t, semilla + 7);
  const sy = 1 + 0.050 * n1;
  return {sy, sx: 1 - 0.45 * (sy - 1) + 0.015 * n3, skewDeg: 2.6 * n2, glow: 1 + 0.10 * (0.7 * n1 + 0.3 * n3)};
};

// cámara: deriva suave de mano (px a 1080p); cada capa la recibe multiplicada por su paralaje
export const camara = (t: number, semilla: number) => ({
  x: 9 * Math.sin(TAU * 0.31 * t + semilla) + 3 * Math.sin(TAU * 0.6 * t + 2 * semilla),
  y: 3 * Math.sin(TAU * 0.23 * t + 1.3 * semilla) + 1.5 * Math.sin(TAU * 0.61 * t + semilla),
});
