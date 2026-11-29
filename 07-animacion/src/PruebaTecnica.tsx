import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

// Prueba técnica de 5 s (120 fotogramas a 24 FPS). Figuras geométricas PROVISIONALES:
// no son personajes ni escenarios definitivos y no contienen contenido histórico.
const FONT = 'DejaVu Sans, Arial, sans-serif';

const Escena: React.FC<{color: string; fondo: string; dx: number}> = ({color, fondo, dx}) => {
  const f = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = f / durationInFrames;
  const zoom = interpolate(t, [0, 1], [1, 1.25]);       // cámara: zoom
  const pan = interpolate(t, [0, 1], [0, dx]);           // cámara: paneo
  const giro = interpolate(f, [0, durationInFrames], [0, 90]);
  const salto = spring({frame: f, fps, config: {damping: 12}});
  return (
    <AbsoluteFill style={{background: fondo, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${zoom}) translateX(${pan}px)`}}>
        <div style={{position: 'absolute', left: 300, top: 300, width: 300, height: 300, background: color, transform: `rotate(${giro}deg) scale(${salto})`}} />
        <div style={{position: 'absolute', left: 900, top: 380, width: 260, height: 260, borderRadius: '50%', background: '#f2c14e'}} />
        <div style={{position: 'absolute', left: 1350, top: 300, width: 0, height: 0, borderLeft: '150px solid transparent', borderRight: '150px solid transparent', borderBottom: `260px solid ${color}`}} />
        <div style={{position: 'absolute', left: 0, top: 800, width: 1920, height: 280, background: 'rgba(0,0,0,0.35)'}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const PruebaTecnica: React.FC = () => {
  const f = useCurrentFrame();
  const texto = interpolate(f, [8, 30], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const fade = interpolate(f, [52, 60, 66], [0, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const cierre = interpolate(f, [100, 120], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Sequence from={0} durationInFrames={72}><Escena color="#c0392b" fondo="#1b2a41" dx={-120} /></Sequence>
      <Sequence from={48} durationInFrames={72}><Escena color="#2e86ab" fondo="#3d2c3e" dx={140} /></Sequence>
      {/* transición: fundido por negro entre escenas */}
      <AbsoluteFill style={{background: '#000', opacity: fade * 0.9}} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <div style={{fontFamily: FONT, fontSize: 84, color: '#fff', opacity: texto, transform: `translateY(${(1 - texto) * 40}px)`, letterSpacing: 4}}>
          PRUEBA TÉCNICA · FASE 00
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 60}}>
        <div style={{fontFamily: FONT, fontSize: 36, color: '#fff', opacity: cierre}}>GLOBALT_ROBOTICS</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
