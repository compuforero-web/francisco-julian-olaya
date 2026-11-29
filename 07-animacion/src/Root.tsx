import {Composition} from 'remotion';
import {PruebaTecnica} from './PruebaTecnica';

export const Root: React.FC = () => (
  <Composition id="PruebaTecnica" component={PruebaTecnica}
    durationInFrames={120} fps={24} width={1920} height={1080} />
);
