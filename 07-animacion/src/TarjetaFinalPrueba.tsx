import {AbsoluteFill} from 'remotion';

// Tarjeta final PROVISIONAL de 6 s (144 fotogramas a 24 fps), estática. Sirve para evaluar legibilidad
// (Orden 006 / adenda 006-A). No es diseño definitivo. Tipografía de prueba: DejaVu Sans (del sistema).
// Texto del crédito exigido por dirección: «Una producción de GLOBALT EU». Fuentes sin URL.
// Variante A: tamaños recomendados. Variante B: texto pequeño (contraste de la prueba).
export type Variante = 'A' | 'B';
const FONT = 'DejaVu Sans, Arial, sans-serif';
const FONDO = '#0B1220';
const BLANCO = '#FFFFFF';
const GRIS = '#D5DCE8';

export const TarjetaFinalPrueba: React.FC<{variante: Variante}> = ({variante}) => {
  const A = variante === 'A';
  const credito = A ? 84 : 44;
  const etiqueta = A ? 46 : 28;
  const fuente = A ? 58 : 30;
  const lh = A ? 1.3 : 1.35;
  return (
    <AbsoluteFill style={{background: FONDO, fontFamily: FONT, padding: '108px 192px', justifyContent: 'center'}}>
      <div style={{color: BLANCO, fontSize: credito, fontWeight: 700, lineHeight: 1.2}}>Una producción de GLOBALT EU</div>
      <div style={{height: 6, width: 220, background: GRIS, margin: `${A ? 52 : 28}px 0`}} />
      <div style={{color: GRIS, fontSize: etiqueta, letterSpacing: 2, marginBottom: A ? 18 : 12}}>FUENTES</div>
      <div style={{color: BLANCO, fontSize: fuente, lineHeight: lh}}>
        <div>Academia Colombiana de Historia</div>
        <div>Boletines de Historia y Antigüedades 222 y 248</div>
        <div>Banco de la República</div>
        <div>Alcaldía de La Mesa, Cundinamarca</div>
      </div>
    </AbsoluteFill>
  );
};
