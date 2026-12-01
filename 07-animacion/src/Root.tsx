import React from 'react';
import {Composition, Series} from 'remotion';
import {PruebaTecnica} from './PruebaTecnica';
import {TarjetaFinalPrueba} from './TarjetaFinalPrueba';
import {AnimaticV04, AnimaticProps} from './AnimaticV04';
import literal from './datos/animatic_v04_literal.props.json';
import {EscenaE05, EscenaE05Props} from './EscenaE05';
import {EscenaE05V13, Escena13Props} from './EscenaE05V13';
import escenas from './datos/escenas_e05.props.json';

const ORDEN_012 = ['P07', 'P09a', 'P09b', 'P10'] as const;
const e012 = (id: string) => (escenas.escenas_012 as unknown as Record<string, EscenaE05Props>)[id];
const NOTA_MUESTRA = 'Selección de planos no contiguos · sin locución definitiva';
const TOTAL_012 = ORDEN_012.reduce((a, id) => a + e012(id).fotogramas, 0);   // 114 + 48 + 36 + 48 = 246 f = 10,25 s

const Muestra012: React.FC = () => (
  <Series>
    {ORDEN_012.map((id) => (
      <Series.Sequence key={id} durationInFrames={e012(id).fotogramas}>
        <EscenaE05 {...e012(id)} nota_muestra={NOTA_MUESTRA} />
      </Series.Sequence>
    ))}
  </Series>
);

const e013 = (id: string) => (escenas.escenas_013 as unknown as Record<string, Escena13Props>)[id];
const TOTAL_013 = ORDEN_012.reduce((a, id) => a + e013(id).fotogramas, 0);   // 246 f = 10,25 s, igual que Muestra012
const NOTA_013 = 'Selección de planos no contiguos · sin locución definitiva · prototipo de movimiento';
const Muestra013: React.FC = () => (
  <Series>
    {ORDEN_012.map((id) => (
      <Series.Sequence key={id} durationInFrames={e013(id).fotogramas}>
        <EscenaE05V13 {...e013(id)} nota_muestra={NOTA_013} />
      </Series.Sequence>
    ))}
  </Series>
);

export const Root: React.FC = () => (
  <>
    <Composition id="PruebaTecnica" component={PruebaTecnica}
      durationInFrames={120} fps={24} width={1920} height={1080} />
    {/* Provisional (Orden 006): tarjeta final de 6 s para evaluar legibilidad */}
    <Composition id="TarjetaFinalPrueba" component={TarjetaFinalPrueba}
      durationInFrames={144} fps={24} width={1920} height={1080} defaultProps={{variante: 'A' as const}} />
    {/* Provisional (Orden 007): animatic de 60 s del guion V04; los datos reales llegan con --props */}
    <Composition id="AnimaticV04" component={AnimaticV04}
      durationInFrames={1440} fps={24} width={1920} height={1080} defaultProps={literal as unknown as AnimaticProps} />
    {/* Provisional (Orden 010): escenas P07, P09 y P10 con el PAQ-01; los PNG llegan con --public-dir (fuera de Git) */}
    {(['P07', 'P09', 'P10'] as const).map((id) => {
      const e = (escenas.escenas as unknown as Record<string, EscenaE05Props>)[id];
      return <Composition key={id} id={'Escena' + id} component={EscenaE05} durationInFrames={e.fotogramas}
        fps={24} width={1920} height={1080} defaultProps={e} />;
    })}
    {/* Orden 012: planos refinados y muestra concatenada de 10,25 s (selección de planos no contiguos) */}
    {ORDEN_012.map((id) => (
      <Composition key={id} id={'Escena012' + id} component={EscenaE05} durationInFrames={e012(id).fotogramas}
        fps={24} width={1920} height={1080} defaultProps={e012(id)} />
    ))}
    {ORDEN_012.map((id) => (
      <Composition key={id} id={'Escena013' + id} component={EscenaE05V13} durationInFrames={e013(id).fotogramas}
        fps={24} width={1920} height={1080} defaultProps={e013(id)} />
    ))}
    <Composition id="Muestra013" component={Muestra013} durationInFrames={TOTAL_013} fps={24} width={1920} height={1080} />
    <Composition id="Muestra012" component={Muestra012} durationInFrames={TOTAL_012} fps={24} width={1920} height={1080} />
  </>
);
