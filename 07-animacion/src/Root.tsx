import {Composition} from 'remotion';
import {PruebaTecnica} from './PruebaTecnica';
import {TarjetaFinalPrueba} from './TarjetaFinalPrueba';

export const Root: React.FC = () => (
  <>
    <Composition id="PruebaTecnica" component={PruebaTecnica}
      durationInFrames={120} fps={24} width={1920} height={1080} />
    {/* Provisional (Orden 006): tarjeta final de 6 s para evaluar legibilidad */}
    <Composition id="TarjetaFinalPrueba" component={TarjetaFinalPrueba}
      durationInFrames={144} fps={24} width={1920} height={1080} defaultProps={{variante: 'A' as const}} />
  </>
);
