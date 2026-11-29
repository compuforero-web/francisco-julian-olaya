#!/usr/bin/env node
// Sintetiza cada segmento con eSpeak NG (mespeak, voz es-la = español latinoamericano) y lo coloca en su
// hueco de la línea de tiempo. Prueba PROVISIONAL de temporización: no es una voz profesional.
// Uso: node sintetizar.js --segmentos ../../06-audio/segmentos_locucion_v03.json --salida DIR \
//        [--velocidad 150] [--tono 40] [--variante m3] [--grupo principal,epilogo_c]
const fs = require("fs"), path = require("path"), cp = require("child_process");
const meSpeak = require("mespeak");
const a = process.argv.slice(2), opt = (k, d) => { const i = a.indexOf("--" + k); return i >= 0 ? a[i + 1] : d; };
const seg = JSON.parse(fs.readFileSync(opt("segmentos"), "utf8"));
const salida = opt("salida"); fs.mkdirSync(salida, { recursive: true });
const velocidad = +opt("velocidad", 150), tono = +opt("tono", 40), variante = opt("variante", "m3");
const grupos = opt("grupo", "principal,epilogo_c").split(",");
meSpeak.loadConfig(require("mespeak/src/mespeak_config.json"));
meSpeak.loadVoice(require("mespeak/voices/es-la.json"));
const lista = seg.segmentos.filter(s => grupos.includes(s.grupo));
const ent = []; let filtro = [], i = 0;
for (const s of lista) {
  const wav = path.join(salida, `${s.id}.wav`);
  const buf = meSpeak.speak(s.texto, { rawdata: "buffer", speed: velocidad, pitch: tono, variant: variante, voice: "es-la" });
  fs.writeFileSync(wav, buf);
  ent.push("-i", wav);
  filtro.push(`[${i}:a]aresample=48000,adelay=${Math.round(s.inicio_s * 1000)}|${Math.round(s.inicio_s * 1000)}[a${i}]`);
  i++;
}
const mezcla = filtro.join(";") + ";" + lista.map((_, k) => `[a${k}]`).join("") + `amix=inputs=${lista.length}:normalize=0[o]`;
const out = path.join(salida, `locucion_provisional_v${velocidad}.wav`);
cp.execFileSync("ffmpeg", ["-v", "error", "-y", ...ent, "-filter_complex", mezcla, "-map", "[o]", "-ac", "1", "-ar", "48000", out]);
console.log(JSON.stringify({ salida: out, velocidad, tono, variante, voz: "es-la", motor: "mespeak 2.0.2 (eSpeak NG)", segmentos: lista.map(s => s.id) }));
