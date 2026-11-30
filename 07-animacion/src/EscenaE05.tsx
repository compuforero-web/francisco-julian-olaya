import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

// ESCENAS PROVISIONALES P07, P09 y P10 (Orden 010): escenario E05 y protagonista C01 con movimiento 2.5D.
// Los PNG del PAQ-01 NO están en Git: se leen con staticFile() de la carpeta indicada por --public-dir
// (ver 03-storyboard/INTEGRACION_PAQ01.md). Efectos (vela, polvo, grano, viñeta, fundido), rótulos, subtítulo y
// etiqueta de IA se generan por código. Con `sintetico: true` se dibuja un aviso: NO es arte real.
export type CapaE05 = {
  id: string; archivo: string; tipo: string; z: number; parallax: number; cubre_px: number;
  aspecto: number; anclaje: [number, number]; respira: boolean; fundido_superior: number;
  fundido_inferior?: number; filtro?: string; opacidad?: number;
};
export type Frase = {f0: number; f1: number; texto: string};
export type VelaAncla = {capa: string; fx: number; fy: number};
export type EscenaE05Props = {
  id: string; bloque: string; fotogramas: number; plano: string; accion: string;
  zoom: [number, number]; pan_x_pct: [number, number]; movimiento: string; fundido_entrada: number;
  capas: CapaE05[]; vela: {x: number; y: number}; vela_ancla: VelaAncla | null; subtitulo: string; rotulo: string;
  etiquetaIa: string; tamanoEtiquetaPx: number; sintetico: boolean;
  // Orden 012 (opcionales): frases breves, sombra de contacto, oscurecimiento de bordes, nota de muestra
  frases?: Frase[]; sombra?: {capa: string; fx: number; fy: number; ancho_px: number; opacidad: number} | null;
  bordes_oscuros?: number; luz_vela?: number; nota_muestra?: string; subtitulo_px?: number; ocultar_subtitulo?: boolean;
};

const FONT = 'DejaVu Sans, Arial, sans-serif';
const W = 1920, H = 1080;
const BLANCO = '#F6F1E4', NEGRO = '#14100C', VELA = '#E9A64B';

// ruido determinista (sin Math.random: el render debe ser reproducible)
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// misma geometría que tools/storyboard/verificar_paquete.py (colocar)
const geometria = (c: CapaE05, zoom: number, pan: number) => {
  const w = c.cubre_px * zoom;
  const h = w / c.aspecto;
  const cx = W / 2 + (c.anclaje[0] / 100 * W - W / 2) * zoom - (pan / 100) * W * c.parallax;
  const cy = H / 2 + (c.anclaje[1] / 100 * H - H / 2) * zoom;
  return {w, h, cx, cy};
};

const mascara = (c: CapaE05): React.CSSProperties => {
  const sup = c.fundido_superior > 0, inf = (c.fundido_inferior ?? 0) > 0;
  if (!sup && !inf) return {};
  const st: string[] = [];
  st.push(sup ? 'transparent 0%' : 'black 0%');
  if (sup) st.push(`black ${c.fundido_superior * 100}%`);
  if (inf) st.push(`black ${(1 - (c.fundido_inferior ?? 0)) * 100}%`);
  st.push(inf ? 'transparent 100%' : 'black 100%');
  const g = `linear-gradient(to bottom, ${st.join(', ')})`;
  return {WebkitMaskImage: g, maskImage: g};
};

const Capa: React.FC<{c: CapaE05; zoom: number; pan: number; f: number; fps: number}> = ({c, zoom, pan, f, fps}) => {
  const g = geometria(c, zoom, pan);
  const {w, h, cx} = g;
  let cy = g.cy;
  let rot = 0;
  if (c.respira) {                       // respiración sutil (≤ 6 px) y leve giro de cabeza; sin sincronía labial
    const ciclo = Math.sin((2 * Math.PI * f) / (fps * 4));
    cy += ciclo * 4;
    if (c.id.endsWith('-D')) rot = ciclo * 0.4;
  }
  return (
    <Img src={staticFile(c.archivo)}
      style={{position: 'absolute', left: cx - w / 2, top: cy - h / 2, width: w, height: h, transform: `rotate(${rot}deg)`,
        ...(c.filtro ? {filter: c.filtro} : {}), ...(c.opacidad !== undefined ? {opacity: c.opacidad} : {}),
        ...mascara(c)}} />
  );
};

const Polvo: React.FC<{f: number}> = ({f}) => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    {Array.from({length: 28}).map((_, i) => {
      const x = (hash(i) * W + f * (0.15 + hash(i + 50) * 0.35)) % W;
      const y = (hash(i + 100) * H - f * (0.1 + hash(i + 150) * 0.25) + H * 4) % H;
      const o = 0.10 + 0.25 * hash(i + 200);
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: 3 + hash(i + 7) * 4, height: 3 + hash(i + 7) * 4, borderRadius: '50%', background: '#F6E7C8', opacity: o}} />;
    })}
  </AbsoluteFill>
);

export const EscenaE05: React.FC<EscenaE05Props> = (p) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = interpolate(f, [0, p.fotogramas - 1], [0, 1], {easing: Easing.inOut(Easing.sin), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const zoom = p.zoom[0] + (p.zoom[1] - p.zoom[0]) * t;
  const pan = p.pan_x_pct[0] + (p.pan_x_pct[1] - p.pan_x_pct[0]) * t;
  const parpadeo = 0.82 + 0.18 * Math.sin(f * 0.9) * hash(Math.floor(f / 3)) + 0.06 * Math.sin(f * 0.23);
  const entrada = p.fundido_entrada > 0 ? interpolate(f, [0, p.fundido_entrada], [1, 0], {extrapolateRight: 'clamp'}) : 0;
  let vx = p.vela.x / 100 * W, vy = p.vela.y / 100 * H;
  const ancla = p.vela_ancla ? p.capas.find((c) => c.id === p.vela_ancla!.capa) : undefined;
  if (p.vela_ancla && ancla) {   // el resplandor sigue a la vela dibujada con la cámara
    const g = geometria(ancla, zoom, pan);
    vx = g.cx - g.w / 2 + p.vela_ancla.fx * g.w;
    vy = g.cy - g.h / 2 + p.vela_ancla.fy * g.h;
  }
  const capas = [...p.capas].sort((a, b) => b.z - a.z);   // de lejos a cerca
  // sombra de contacto: elipse suave bajo los pies, anclada a la capa del personaje (sigue cámara y respiración)
  let sombra: React.ReactNode = null;
  if (p.sombra) {
    const c = p.capas.find((x) => x.id === p.sombra!.capa);
    if (c) {
      const g = geometria(c, zoom, pan);
      const sx = g.cx - g.w / 2 + p.sombra.fx * g.w, sy = g.cy - g.h / 2 + p.sombra.fy * g.h;
      const aw = p.sombra.ancho_px * zoom;
      sombra = <div style={{position: 'absolute', left: sx - aw / 2, top: sy - aw * 0.07, width: aw, height: aw * 0.14, borderRadius: '50%',
        background: 'radial-gradient(ellipse at center, rgba(8,6,4,0.85) 0%, rgba(8,6,4,0.45) 45%, rgba(8,6,4,0) 72%)', opacity: p.sombra.opacidad, filter: 'blur(5px)'}} />;
    }
  }
  const idxP = capas.findIndex((c) => c.tipo === 'personaje');
  const frase = (p.frases ?? []).find((fr) => f >= fr.f0 && f < fr.f1);
  const textoSub = p.frases ? (frase ? frase.texto : '') : p.subtitulo;
  const opSub = frase ? interpolate(f, [frase.f0, frase.f0 + 5, frase.f1 - 4, frase.f1], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 1;
  const be = p.bordes_oscuros ?? 0;
  return (
    <AbsoluteFill style={{background: NEGRO, fontFamily: FONT}}>
      {capas.map((c, i) => (
        <React.Fragment key={c.id}>
          {i === idxP ? sombra : null}
          <Capa c={c} zoom={zoom} pan={pan} f={f} fps={fps} />
        </React.Fragment>
      ))}
      {/* luz de la vela por código: resplandor cálido que parpadea (intensidad reducida en la Orden 012) */}
      <AbsoluteFill style={{pointerEvents: 'none', mixBlendMode: 'screen', opacity: (p.luz_vela ?? 0.38) * parpadeo,
        background: `radial-gradient(circle at ${vx}px ${vy}px, rgba(233,166,75,0.55) 0px, rgba(233,166,75,0.18) 260px, rgba(233,166,75,0) 620px)`}} />
      <Polvo f={f} />
      {/* ambiente nocturno: oscurece los bordes laterales (chimenea y farol del fondo) para dejar una sola fuente motivada */}
      {be > 0 ? <AbsoluteFill style={{pointerEvents: 'none', background: `linear-gradient(to right, rgba(10,8,12,${be}) 0%, rgba(10,8,12,${be * 0.55}) 12%, rgba(10,8,12,0) 30%, rgba(10,8,12,0) 78%, rgba(10,8,12,${be * 0.5}) 92%, rgba(10,8,12,${be * 0.85}) 100%)`}} /> : null}
      {/* viñeta */}
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(ellipse at center, rgba(20,16,12,0) 50%, rgba(20,16,12,0.6) 100%)'}} />
      {/* grano leve y constante */}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'overlay', opacity: 0.12, pointerEvents: 'none'}}>
        <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 8} /></filter>
        <rect width={W} height={H} filter="url(#g)" />
      </svg>
      {/* degradado inferior discreto bajo el subtítulo */}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 300, pointerEvents: 'none',
        background: 'linear-gradient(to top, rgba(10,8,6,0.72) 0%, rgba(10,8,6,0.35) 55%, rgba(10,8,6,0) 100%)'}} />
      {p.rotulo ? (
        <div style={{position: 'absolute', left: 96, top: 54, color: BLANCO, fontSize: 36, background: 'rgba(10,8,6,0.55)', padding: '6px 18px',
          opacity: interpolate(f, [4, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{p.rotulo}</div>
      ) : null}
      {/* subtítulo: frase breve provisional (texto V04 repartido; sincronía definitiva pendiente), margen seguro inferior */}
      {textoSub && !p.ocultar_subtitulo ? (
        <div style={{position: 'absolute', left: 240, right: 240, bottom: 100, textAlign: 'center', color: BLANCO, fontSize: p.subtitulo_px ?? 52, lineHeight: 1.22,
          textShadow: '0 2px 6px rgba(0,0,0,0.95), 0 0 14px rgba(0,0,0,0.8)', opacity: opSub}}>{textoSub}</div>
      ) : null}
      {/* etiqueta permanente de recreación con IA: esquina superior derecha, una línea */}
      <div style={{position: 'absolute', right: 96, top: 54, textAlign: 'right', color: BLANCO, fontSize: p.tamanoEtiquetaPx, lineHeight: 1.1, whiteSpace: 'nowrap',
        background: 'rgba(10,8,6,0.62)', padding: '6px 16px'}}>{p.etiquetaIa}
        {p.nota_muestra ? <div style={{fontSize: 28, opacity: 0.85, marginTop: 4}}>{p.nota_muestra}</div> : null}
      </div>
      {p.sintetico ? (
        <div style={{position: 'absolute', left: 0, top: 0, right: 0, textAlign: 'center', background: '#FFE600', color: '#000', fontSize: 44, fontWeight: 700, padding: '6px 0'}}>
          PRUEBA SINTÉTICA · NO ES ARTE REAL · NO ES RENDER APROBADO ({p.id})
        </div>
      ) : null}
      <AbsoluteFill style={{background: '#000', opacity: entrada, pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};
