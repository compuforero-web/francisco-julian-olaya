import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

// ESCENAS PROVISIONALES P07, P09 y P10 (Orden 010): escenario E05 y protagonista C01 con movimiento 2.5D.
// Los PNG del PAQ-01 NO están en Git: se leen con staticFile() de la carpeta indicada por --public-dir
// (ver 03-storyboard/INTEGRACION_PAQ01.md). Efectos (vela, polvo, grano, viñeta, fundido), rótulos, subtítulo y
// etiqueta de IA se generan por código. Con `sintetico: true` se dibuja un aviso: NO es arte real.
export type CapaE05 = {
  id: string; archivo: string; tipo: string; z: number; parallax: number; cubre_px: number;
  aspecto: number; anclaje: [number, number]; respira: boolean; fundido_superior: number;
};
export type VelaAncla = {capa: string; fx: number; fy: number};
export type EscenaE05Props = {
  id: string; bloque: string; fotogramas: number; plano: string; accion: string;
  zoom: [number, number]; pan_x_pct: [number, number]; movimiento: string; fundido_entrada: number;
  capas: CapaE05[]; vela: {x: number; y: number}; vela_ancla: VelaAncla | null; subtitulo: string; rotulo: string;
  etiquetaIa: string; tamanoEtiquetaPx: number; sintetico: boolean;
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
        ...(c.fundido_superior > 0 ? {WebkitMaskImage: `linear-gradient(to bottom, transparent 0%, black ${c.fundido_superior * 100}%)`, maskImage: `linear-gradient(to bottom, transparent 0%, black ${c.fundido_superior * 100}%)`} : {})}} />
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
  return (
    <AbsoluteFill style={{background: NEGRO, fontFamily: FONT}}>
      {capas.map((c) => <Capa key={c.id} c={c} zoom={zoom} pan={pan} f={f} fps={fps} />)}
      {/* luz de la vela por código: resplandor cálido que parpadea, a la derecha del encuadre */}
      <AbsoluteFill style={{pointerEvents: 'none', mixBlendMode: 'screen', opacity: 0.38 * parpadeo,
        background: `radial-gradient(circle at ${vx}px ${vy}px, rgba(233,166,75,0.55) 0px, rgba(233,166,75,0.18) 260px, rgba(233,166,75,0) 620px)`}} />
      <Polvo f={f} />
      {/* viñeta */}
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(ellipse at center, rgba(20,16,12,0) 55%, rgba(20,16,12,0.55) 100%)'}} />
      {/* grano leve y constante */}
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'overlay', opacity: 0.12, pointerEvents: 'none'}}>
        <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 8} /></filter>
        <rect width={W} height={H} filter="url(#g)" />
      </svg>
      {p.rotulo ? (
        <div style={{position: 'absolute', left: 192, top: 108, color: BLANCO, fontSize: 40, background: 'rgba(20,16,12,0.7)', padding: '8px 22px',
          opacity: interpolate(f, [4, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{p.rotulo}</div>
      ) : null}
      {/* subtítulo (texto de V04; la sincronía con la voz real está pendiente) */}
      <div style={{position: 'absolute', left: 192, right: 192, bottom: 270, textAlign: 'center', color: BLANCO, fontSize: 46, lineHeight: 1.25,
        background: 'rgba(28,42,63,0.78)', padding: '10px 24px'}}>{p.subtitulo}</div>
      {/* etiqueta permanente de recreación con IA: 60 px, margen seguro inferior derecho */}
      <div style={{position: 'absolute', right: 192, bottom: 108, maxWidth: 780, textAlign: 'right', color: BLANCO, fontSize: p.tamanoEtiquetaPx, lineHeight: 1.1,
        background: NEGRO, padding: '8px 20px'}}>{p.etiquetaIa}</div>
      {p.sintetico ? (
        <div style={{position: 'absolute', left: 0, top: 0, right: 0, textAlign: 'center', background: '#FFE600', color: '#000', fontSize: 44, fontWeight: 700, padding: '6px 0'}}>
          PRUEBA SINTÉTICA · NO ES ARTE REAL · NO ES RENDER APROBADO ({p.id})
        </div>
      ) : null}
      <AbsoluteFill style={{background: '#000', opacity: entrada, pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};
