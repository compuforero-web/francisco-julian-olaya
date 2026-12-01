import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import type {EscenaE05Props, CapaE05} from './EscenaE05';
import {camara, cabezaD, baseD, cuerpoB, manosE, llama, ruido, D_PIVOTE, D_CORTE} from './movimiento';

// ESCENAS ORGÁNICAS (Orden 013). Misma composición que la orden 012, pero el movimiento es LOCAL y determinista:
//  - P07: respiración y balanceo del cuerpo por tiras (malla vertical; pies y sombra de contacto fijos)
//  - P09a: cabeza rígida con microgiro sobre el cuello + respiración de hombros (sin deformar sombrero, ojos ni nariz)
//  - P09b: encuadre cerrado de manos y mangas; solo respiración de mangas (dedos quietos)
//  - P07/P10: llama de la vela separada (pieza propia sobre una mesa sin llama), luz local oscilante
//  - cámara de mano con paralaje diferencial. El parpadeo se evaluó y se descartó (ver informe 013).
export type Llama13 = {archivo: string; caja_frac: [number, number, number, number]; pivote_frac: [number, number]; capa: string; semilla: number};
export type Capa13 = CapaE05 & {mov?: 'tiras_B' | 'D_compuesto' | 'manos_E' | 'mesa_llama'};
export type Escena13Props = Omit<EscenaE05Props, 'capas'> & {capas: Capa13[]; llama?: Llama13 | null; semilla_cam?: number; nota_muestra?: string};

const FONT = 'DejaVu Sans, Arial, sans-serif';
const W = 1920, H = 1080;
const BLANCO = '#F6F1E4', NEGRO = '#14100C';
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

const geo = (c: Capa13, zoom: number, cam: {x: number; y: number}) => {
  const w = c.cubre_px * zoom, h = w / c.aspecto;
  const cx = W / 2 + (c.anclaje[0] / 100 * W - W / 2) * zoom + cam.x * c.parallax;
  const cy = H / 2 + (c.anclaje[1] / 100 * H - H / 2) * zoom + cam.y * c.parallax;
  return {w, h, cx, cy, left: cx - w / 2, top: cy - h / 2};
};

const mascaraCapa = (c: Capa13): React.CSSProperties => {
  const sup = c.fundido_superior > 0, inf = (c.fundido_inferior ?? 0) > 0;
  if (!sup && !inf) return {};
  const st: string[] = [sup ? 'transparent 0%' : 'black 0%'];
  if (sup) st.push(`black ${c.fundido_superior * 100}%`);
  if (inf) st.push(`black ${(1 - (c.fundido_inferior ?? 0)) * 100}%`);
  st.push(inf ? 'transparent 100%' : 'black 100%');
  const g = `linear-gradient(to bottom, ${st.join(', ')})`;
  return {WebkitMaskImage: g, maskImage: g};
};

// Malla vertical: la imagen se corta en n tiras que se solapan 2 px; cada tira recibe su propio desplazamiento y escala
// horizontal según fn(y, t). Es una deformación continua (la diferencia entre tiras contiguas es < 0,2 px).
const Tiras: React.FC<{src: string; g: ReturnType<typeof geo>; n: number; fn: (y: number) => {dx: number; dy: number; sx: number}; filtro?: string}> = ({src, g, n, fn, filtro}) => {
  const th = g.h / n;
  return (
    <>
      {Array.from({length: n}).map((_, i) => {
        const y0 = i / n, d = fn((i + 0.5) / n);
        return (
          <div key={i} style={{position: 'absolute', left: g.left, top: g.top + y0 * g.h, width: g.w, height: th + (i < n - 1 ? 2 : 0), overflow: 'hidden',
            transform: `translate(${d.dx * g.w}px, ${d.dy * g.w}px) scaleX(${d.sx})`, transformOrigin: '50% 50%', ...(filtro ? {filter: filtro} : {})}}>
            <Img src={staticFile(src)} style={{position: 'absolute', left: 0, top: -y0 * g.h, width: g.w, height: g.h}} />
          </div>
        );
      })}
    </>
  );
};

const Polvo: React.FC<{f: number}> = ({f}) => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    {Array.from({length: 22}).map((_, i) => {
      const x = (hash(i) * W + f * (0.12 + hash(i + 50) * 0.3)) % W;
      const y = (hash(i + 100) * H - f * (0.08 + hash(i + 150) * 0.2) + H * 4) % H;
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: 3 + hash(i + 7) * 3, height: 3 + hash(i + 7) * 3, borderRadius: '50%', background: '#F6E7C8', opacity: 0.08 + 0.2 * hash(i + 200)}} />;
    })}
  </AbsoluteFill>
);

export const EscenaE05V13: React.FC<Escena13Props> = (p) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const k = interpolate(f, [0, p.fotogramas - 1], [0, 1], {easing: Easing.inOut(Easing.sin), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const zoom = p.zoom[0] + (p.zoom[1] - p.zoom[0]) * k;
  const cam = camara(t, p.semilla_cam ?? 1);
  const entrada = p.fundido_entrada > 0 ? interpolate(f, [0, p.fundido_entrada], [1, 0], {extrapolateRight: 'clamp'}) : 0;
  const capas = [...p.capas].sort((a, b) => b.z - a.z);
  const ll = p.llama ? llama(t, p.llama.semilla) : null;
  const glowRef: {v: {x: number; y: number; r: number} | null} = {v: null};

  const dibuja = (c: Capa13) => {
    const g = geo(c, zoom, cam);
    const filtro = c.filtro;
    if (c.mov === 'tiras_B') return <Tiras key={c.id} src={c.archivo} g={g} n={48} fn={(y) => cuerpoB(y, t)} filtro={filtro} />;
    if (c.mov === 'D_compuesto') {
      const h = cabezaD(t);
      const px = D_PIVOTE.x * 100, py = D_PIVOTE.y * 100;
      const baseMask = `linear-gradient(to bottom, transparent ${D_CORTE.base * 100 - 0.5}%, black ${D_CORTE.base * 100 + 0.4}%)`;
      const headMask = `linear-gradient(to bottom, black ${D_CORTE.base * 100}%, transparent ${D_CORTE.fin * 100}%)`;
      return (
        <div key={c.id} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, ...mascaraCapa(c)}}>
          {/* base (hombros y pecho) con respiración; oculta la zona de la cabeza para que no haya doble contorno */}
          <div style={{position: 'absolute', left: g.left, top: g.top, width: g.w, height: g.h, WebkitMaskImage: baseMask, maskImage: baseMask}}>
            <Tiras key="b" src={c.archivo} g={{...g, left: 0, top: 0}} n={40} fn={(y) => baseD(y, t)} filtro={filtro} />
          </div>
          {/* cabeza rígida: giro mínimo alrededor de la base del cuello, fundida hacia abajo sobre la base opaca */}
          <div style={{position: 'absolute', left: g.left, top: g.top, width: g.w, height: g.h, WebkitMaskImage: headMask, maskImage: headMask,
            transformOrigin: `${px}% ${py}%`, transform: `translate(${h.dx * g.w}px, ${h.dy * g.w}px) rotate(${h.rotDeg}deg)`}}>
            <Img src={staticFile(c.archivo)} style={{position: 'absolute', left: 0, top: 0, width: g.w, height: g.h, ...(filtro ? {filter: filtro} : {})}} />
          </div>
        </div>
      );
    }
    if (c.mov === 'manos_E') {
      const m = manosE(t);
      return <div key={c.id} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, ...mascaraCapa(c)}}>
        <Img src={staticFile(c.archivo)} style={{position: 'absolute', left: g.left, top: g.top + m.dy * g.w, width: g.w, height: g.h, transform: `scaleX(${m.sx})`, ...(filtro ? {filter: filtro} : {})}} />
      </div>;
    }
    // capa estática (y mesa con llama separada)
    const img = <Img key={c.id} src={staticFile(c.archivo)} style={{position: 'absolute', left: g.left, top: g.top, width: g.w, height: g.h, ...(filtro ? {filter: filtro} : {}), ...mascaraCapa(c)}} />;
    if (c.mov === 'mesa_llama' && p.llama && ll) {
      const [fx0, fy0, fx1, fy1] = p.llama.caja_frac;
      const bx = g.left + fx0 * g.w, by = g.top + fy0 * g.h, bw = (fx1 - fx0) * g.w, bh = (fy1 - fy0) * g.h;
      const pvx = p.llama.pivote_frac[0] * 100, pvy = p.llama.pivote_frac[1] * 100;
      glowRef.v = {x: bx + bw * 0.5, y: by + bh * 0.55, r: g.w * 0.20};
      return (
        <React.Fragment key={c.id}>
          {img}
          <Img src={staticFile(p.llama.archivo)} style={{position: 'absolute', left: bx, top: by, width: bw, height: bh, transformOrigin: `${pvx}% ${pvy}%`,
            transform: `skewX(${ll.skewDeg}deg) scale(${ll.sx}, ${ll.sy})`}} />
        </React.Fragment>
      );
    }
    return img;
  };

  const frase = (p.frases ?? []).find((fr) => f >= fr.f0 && f < fr.f1);
  const opSub = frase ? interpolate(f, [frase.f0, frase.f0 + 5, frase.f1 - 4, frase.f1], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 1;
  const be = p.bordes_oscuros ?? 0;
  const nodos = capas.map(dibuja);
  // luz local de la vela: resplandor cálido alrededor de la llama (no parpadea toda la imagen); oscila con la llama
  const glowPos = glowRef.v;
  const glow = glowPos && ll ? (
    <AbsoluteFill style={{pointerEvents: 'none', mixBlendMode: 'screen', opacity: (p.luz_vela ?? 0.3) * ll.glow,
      background: `radial-gradient(circle at ${glowPos.x}px ${glowPos.y}px, rgba(233,166,75,0.55) 0px, rgba(233,166,75,0.18) ${glowPos.r}px, rgba(233,166,75,0) ${glowPos.r * 2.4}px)`}} />
  ) : null;
  // sombra de contacto estable (los pies no se mueven)
  let sombra: React.ReactNode = null;
  if (p.sombra) {
    const c = p.capas.find((x) => x.id === p.sombra!.capa);
    if (c) {
      const g = geo(c, zoom, cam);
      const sx = g.cx - g.w / 2 + p.sombra.fx * g.w, sy = g.cy - g.h / 2 + p.sombra.fy * g.h, aw = p.sombra.ancho_px * zoom;
      sombra = <div style={{position: 'absolute', left: sx - aw / 2, top: sy - aw * 0.07, width: aw, height: aw * 0.14, borderRadius: '50%',
        background: 'radial-gradient(ellipse at center, rgba(8,6,4,0.85) 0%, rgba(8,6,4,0.45) 45%, rgba(8,6,4,0) 72%)', opacity: p.sombra.opacidad, filter: 'blur(5px)'}} />;
    }
  }
  const idxP = capas.findIndex((c) => c.tipo === 'personaje');
  return (
    <AbsoluteFill style={{background: NEGRO, fontFamily: FONT}}>
      {nodos.map((n, i) => <React.Fragment key={i}>{i === idxP ? sombra : null}{n}</React.Fragment>)}
      {glow}
      <Polvo f={f} />
      {be > 0 ? <AbsoluteFill style={{pointerEvents: 'none', background: `linear-gradient(to right, rgba(10,8,12,${be}) 0%, rgba(10,8,12,${be * 0.55}) 12%, rgba(10,8,12,0) 30%, rgba(10,8,12,0) 78%, rgba(10,8,12,${be * 0.5}) 92%, rgba(10,8,12,${be * 0.85}) 100%)`}} /> : null}
      <AbsoluteFill style={{pointerEvents: 'none', background: 'radial-gradient(ellipse at center, rgba(20,16,12,0) 50%, rgba(20,16,12,0.6) 100%)'}} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'overlay', opacity: 0.12, pointerEvents: 'none'}}>
        <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 8} /></filter>
        <rect width={W} height={H} filter="url(#g)" />
      </svg>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 300, pointerEvents: 'none', background: 'linear-gradient(to top, rgba(10,8,6,0.72) 0%, rgba(10,8,6,0.35) 55%, rgba(10,8,6,0) 100%)'}} />
      {p.rotulo ? <div style={{position: 'absolute', left: 96, top: 54, color: BLANCO, fontSize: 36, background: 'rgba(10,8,6,0.55)', padding: '6px 18px',
        opacity: interpolate(f, [4, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{p.rotulo}</div> : null}
      {frase ? <div style={{position: 'absolute', left: 240, right: 240, bottom: 100, textAlign: 'center', color: BLANCO, fontSize: p.subtitulo_px ?? 52, lineHeight: 1.22,
        textShadow: '0 2px 6px rgba(0,0,0,0.95), 0 0 14px rgba(0,0,0,0.8)', opacity: opSub}}>{frase.texto}</div> : null}
      <div style={{position: 'absolute', right: 96, top: 54, textAlign: 'right', color: BLANCO, fontSize: p.tamanoEtiquetaPx, lineHeight: 1.1, whiteSpace: 'nowrap', background: 'rgba(10,8,6,0.62)', padding: '6px 16px'}}>{p.etiquetaIa}
        {p.nota_muestra ? <div style={{fontSize: 28, opacity: 0.85, marginTop: 4}}>{p.nota_muestra}</div> : null}
      </div>
      <AbsoluteFill style={{background: '#000', opacity: entrada, pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};
