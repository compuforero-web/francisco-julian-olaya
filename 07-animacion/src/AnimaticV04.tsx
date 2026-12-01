import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';

// ANIMATIC PROVISIONAL del guion V04 (Orden 007). Solo tarjetas y formas geométricas:
// NO contiene personajes, escenarios ni documentos históricos finales. Tipografía de prueba: DejaVu Sans.
// Los datos (huecos, textos, tiempos de voz, avisos) llegan por --props desde tools/animatic/preparar_animatic.py.
export type Bloque = {
  id: string; nombre: string; grupo: string; inicio_s: number; fin_s: number; texto: string; visual: string;
  voz_inicio_s?: number; voz_fin_s?: number;
};
export type Aviso = {id: string; desde_s: number; hasta_s: number; texto: string};
export type AnimaticProps = {
  variante: string; titulo: string; fps: number; duracion_s: number; etiquetaIa: string; credito: string;
  bloques: Bloque[]; avisos: Aviso[];
};

const FONT = 'DejaVu Sans, Arial, sans-serif';
const BLANCO = '#FFFFFF';
const mmss = (s: number) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

const fondo: Record<string, [string, string]> = {
  b1: ['#0E2A3A', '#16475E'], b2: ['#3B2A1E', '#6B4A2F'], b3: ['#1F2B3F', '#33496B'], b4: ['#16202E', '#2B3A52'],
  b5: ['#2A2A2A', '#3D3D3D'], b6: ['#4A3524', '#8A6A3F'], b7: ['#161A22', '#232A36'], b8: ['#0B1220', '#0B1220'],
};

const Capa: React.FC<{x: number; y: number; w: number; h: number; c: string; r?: number; o?: number; rot?: number}> = ({x, y, w, h, c, r = 0, o = 1, rot = 0}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, background: c, borderRadius: r, opacity: o, transform: `rotate(${rot}deg)`}} />
);
const Colina: React.FC<{x: number; w: number; h: number; c: string}> = ({x, w, h, c}) => (
  <div style={{position: 'absolute', left: x, top: 1080 - h, width: 0, height: 0, borderLeft: `${w / 2}px solid transparent`, borderRight: `${w / 2}px solid transparent`, borderBottom: `${h}px solid ${c}`}} />
);

// ---------- visuales placeholder (formas) ----------
const Visual: React.FC<{b: Bloque}> = ({b}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const dur = Math.round((b.fin_s - b.inicio_s) * fps);
  const t = f / Math.max(dur, 1);
  switch (b.id) {
    case 'b1':
      return (<AbsoluteFill style={{transform: `scale(${1 + 0.08 * t})`}}>
        <Capa x={1300} y={170} w={190} h={190} c="#F2E8C9" r={95} o={0.95} />
        <Colina x={-200} w={1300} h={420} c="#0B3B4A" /><Colina x={600} w={1500} h={340} c="#082C38" /><Colina x={1100} w={1100} h={250} c="#06222C" />
      </AbsoluteFill>);
    case 'b2':
      return (<AbsoluteFill>
        <Colina x={-300 + 80 * t} w={1400} h={460} c="#5A3C25" /><Colina x={500 - 120 * t} w={1500} h={380} c="#4A311F" /><Colina x={1000 - 200 * t} w={1200} h={290} c="#3A2718" />
        <Capa x={160} y={150} w={1600} h={6} c="#C9A66B" o={0.5} />
      </AbsoluteFill>);
    case 'b3':
      return (<AbsoluteFill>
        <Capa x={0} y={760} w={1920} h={320} c="#18233A" />
        <Capa x={780} y={380} w={150} h={400} c="#0C1424" r={75} /><Capa x={980} y={540} w={110} h={240} c="#0C1424" r={55} />
      </AbsoluteFill>);
    case 'b4': {
      const ang = interpolate(t, [0, 1], [-18, 18]);
      return (<AbsoluteFill>
        <Colina x={-200} w={1300} h={400} c="#0F1826" /><Colina x={700} w={1500} h={330} c="#0B121D" />
        <div style={{position: 'absolute', left: 260, top: 120, width: 0, height: 0, borderLeft: '420px solid transparent', borderRight: '420px solid transparent', borderTop: '900px solid rgba(255,240,190,0.16)', transformOrigin: '50% 0%', transform: `rotate(${ang}deg)`}} />
        <Capa x={1450} y={840} w={90} h={60} c="#05080E" r={14} />
      </AbsoluteFill>);
    }
    case 'b5': {
      const lineas = [0, 1, 2, 3, 4, 5, 6, 7, 8];
      return (<AbsoluteFill style={{alignItems: 'center', paddingTop: 190}}>
        <div style={{position: 'absolute', top: 128, fontFamily: FONT, fontSize: 30, color: '#D8D2C0', letterSpacing: 1}}>MARCADOR DE POSICIÓN · facsímil BHA 222, p. 465 (reproducción de 1932 de un impreso de 1816)</div>
        <div style={{width: 700, height: 520, background: '#E9E2D0', boxShadow: '0 24px 60px rgba(0,0,0,0.5)', padding: '48px 56px', boxSizing: 'border-box', overflow: 'hidden'}}>
          {lineas.map((i) => <div key={i} style={{height: 12, background: i === 4 ? '#B5483A' : '#9A937F', opacity: i === 4 ? 0.85 : 0.6, margin: '0 0 28px', width: `${i % 3 === 2 ? 70 : 100}%`}} />)}
        </div>
      </AbsoluteFill>);
    }
    case 'b6':
      return (<AbsoluteFill>
        {[0, 1, 2, 3, 4, 5].map((i) => <Capa key={i} x={140 + i * 270} y={760 + (i % 2) * 40} w={230} h={200} c="#A98757" o={0.5 + 0.05 * i} r={6} />)}
        <Capa x={810} y={430} w={300} h={300} c="#F0D9A0" r={150} o={0.75} />
      </AbsoluteFill>);
    default:
      return null;
  }
};

const Epilogo: React.FC<{b: Bloque}> = ({b}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const ini = ((b.voz_inicio_s ?? b.inicio_s) - b.inicio_s) * fps;
  const fin = ((b.voz_fin_s ?? b.fin_s) - b.inicio_s) * fps;
  const mitad = ini + 0.38 * (fin - ini);
  const a1 = interpolate(f, [ini, ini + 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const a2 = interpolate(f, [mitad, mitad + 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const col = (alpha: number): React.CSSProperties => ({opacity: alpha, width: 700, fontFamily: FONT, color: BLANCO, padding: '40px 44px', background: 'rgba(255,255,255,0.06)', borderTop: '6px solid #C9D1E0'});
  return (<AbsoluteFill style={{flexDirection: 'row', justifyContent: 'center', alignItems: 'center', gap: 60, paddingBottom: 170}}>
    <div style={col(a1)}><div style={{fontSize: 30, letterSpacing: 2, color: '#C9D1E0'}}>EL REGISTRO REALISTA</div><div style={{fontSize: 54, marginTop: 18, lineHeight: 1.2}}>lo presenta como teniente</div></div>
    <div style={col(a2)}><div style={{fontSize: 30, letterSpacing: 2, color: '#F2C14E'}}>EN DISCUSIÓN</div><div style={{fontSize: 54, marginTop: 18, lineHeight: 1.2}}>trayectoria militar<br />fecha exacta de la muerte</div></div>
  </AbsoluteFill>);
};

// Tarjeta final abreviada (V04, 54–60 s). Tamaños de la variante A evaluada en la Orden 006.
const TarjetaFinal: React.FC<{credito: string}> = ({credito}) => (
  <AbsoluteFill style={{background: '#0B1220', fontFamily: FONT, padding: '108px 192px', justifyContent: 'center'}}>
    <div style={{color: BLANCO, fontSize: 84, fontWeight: 700, lineHeight: 1.2}}>{credito}</div>
    <div style={{height: 6, width: 220, background: '#D5DCE8', margin: '48px 0'}} />
    <div style={{color: '#D5DCE8', fontSize: 52, letterSpacing: 2, marginBottom: 16}}>FUENTES HISTÓRICAS</div>
    <div style={{color: BLANCO, fontSize: 58, lineHeight: 1.3}}>
      <div>Academia Colombiana de Historia</div><div>(Boletines 222 y 248)</div><div>Banco de la República</div><div>Alcaldía de La Mesa</div>
    </div>
  </AbsoluteFill>
);

// Subtítulo a nivel raíz: sigue el tiempo REAL de la voz, aunque rebase el hueco de su bloque.
const Subtitulo: React.FC<{b: Bloque; seg: number}> = ({b, seg}) => {
  if (!b.texto || b.voz_inicio_s === undefined || b.voz_fin_s === undefined) return null;
  const op = interpolate(seg, [b.voz_inicio_s - 0.08, b.voz_inicio_s + 0.17, b.voz_fin_s, b.voz_fin_s + 0.25], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (<AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 210, opacity: op}}>
    <div style={{fontFamily: FONT, fontSize: 44, color: BLANCO, background: 'rgba(0,0,0,0.58)', padding: '14px 34px', maxWidth: 1500, textAlign: 'center', lineHeight: 1.25}}>{b.texto}</div>
  </AbsoluteFill>);
};

const BloqueVista: React.FC<{b: Bloque; credito: string}> = ({b, credito}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const dur = Math.round((b.fin_s - b.inicio_s) * fps);
  const [c1, c2] = fondo[b.id] ?? ['#111', '#222'];
  const esTarjeta = b.id === 'b8';
  const fade = esTarjeta ? 1 : interpolate(f, [0, 4, dur - 4, dur], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${c1}, ${c2})`, opacity: fade}}>
      {esTarjeta ? <TarjetaFinal credito={credito} /> : b.id === 'b7' ? <Epilogo b={b} /> : <Visual b={b} />}
    </AbsoluteFill>
  );
};

export const AnimaticV04: React.FC<AnimaticProps> = (p) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const seg = f / fps;
  const actual = p.bloques.find((b) => seg >= b.inicio_s && seg < b.fin_s) ?? p.bloques[p.bloques.length - 1];
  const aviso = p.avisos.find((a) => seg >= a.desde_s && seg < a.hasta_s);
  const esFinal = actual.id === 'b8';
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {p.bloques.map((b) => (
        <Sequence key={b.id} from={Math.round(b.inicio_s * fps)} durationInFrames={Math.round((b.fin_s - b.inicio_s) * fps)}>
          <BloqueVista b={b} credito={p.credito} />
        </Sequence>
      ))}
      {p.bloques.map((b) => <Subtitulo key={b.id} b={b} seg={seg} />)}
      {/* Etiqueta discreta permanente de recreación con IA (no en la tarjeta final, que ya está completa) */}
      {!esFinal && (
        <div style={{position: 'absolute', right: 192, bottom: 128, fontFamily: FONT, fontSize: 30, color: 'rgba(255,255,255,0.8)', background: 'rgba(0,0,0,0.35)', padding: '6px 16px'}}>{p.etiquetaIa}</div>
      )}
      {/* HUD de trabajo: se elimina en la entrega final */}
      <div style={{position: 'absolute', left: 48, top: 36, fontFamily: FONT, fontSize: 26, color: 'rgba(255,255,255,0.75)', background: 'rgba(0,0,0,0.4)', padding: '4px 14px'}}>
        ANIMATIC PROVISIONAL · {p.titulo} · {actual.id.toUpperCase()} {actual.nombre} · {mmss(seg)} / {mmss(p.duracion_s)}
      </div>
      {aviso && (
        <div style={{position: 'absolute', left: 48, right: 48, top: 92, fontFamily: FONT, fontSize: 30, color: '#1A1100', background: '#F2C14E', padding: '8px 18px', fontWeight: 700}}>{aviso.texto}</div>
      )}
    </AbsoluteFill>
  );
};
