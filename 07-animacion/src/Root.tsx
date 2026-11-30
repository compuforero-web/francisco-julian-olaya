import {Composition} from 'remotion';
import {PruebaTecnica} from './PruebaTecnica';
import {TarjetaFinalPrueba} from './TarjetaFinalPrueba';
import {AnimaticV04, AnimaticProps} from './AnimaticV04';
import literal from './datos/animatic_v04_literal.props.json';
import {EscenaE05, EscenaE05Props} from './EscenaE05';
import escenas from './datos/escenas_e05.props.json';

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
  </>
);
