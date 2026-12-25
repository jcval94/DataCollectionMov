"""Lee el guion con una voz sintética local y gratuita (Kokoro) y deja un MP3 con capítulos.

    python voz.py ../guion.md --modelos CARPETA --salida borrador.mp3

CARPETA tiene kokoro-v1.0.onnx y voices-v1.0.bin (ver README.md). No usa ningún servicio de pago.
"""
import argparse, importlib.util, re, subprocess, sys, tempfile
from pathlib import Path

RAIZ = next(p for p in Path(__file__).resolve().parents if (p / "discovery_labs").is_dir())
GUION_PY = RAIZ / "discovery_labs/packages/guion/skill/scripts/guion.py"

# Cómo se escribe -> cómo conviene que lo lea la voz en español.
DECIR = [("Soy JC", "Soy Jota Ce"), ("PCA", "pe, ce, a"), ("Walt Hickey", "Uolt Jiqui"), ("Hickey", "Jiqui"),
         ("Kowalski", "Kovalski"), ("Night Light", "Nait Lait"), ("Northeastern", "Nordístern"),
         ("Nicholas Hankins", "Nícolas Jánkins"), ("Hankins", "Jánkins"), ("Joan,", "Yoan,"),
         ("Bonus track", "Bonus trac"), ("Annette", "Anét"), ("1995", "mil novecientos noventa y cinco"),
         ("1994", "mil novecientos noventa y cuatro"), ("2014", "dos mil catorce"), ("2010", "dos mil diez"),
         ("2024", "dos mil veinticuatro"), ("361", "trescientos sesenta y un"),
         ("337", "trescientos treinta y siete"), ("el 4 de", "el cuatro de")]


# Un poco más lento que la salida del modelo; no cambia el tono.
TEMPO = .94


def decir(texto):
    for escrito, dicho in DECIR:
        texto = texto.replace(escrito, dicho)
    return texto


def leer_guion(ruta):
    spec = importlib.util.spec_from_file_location("guion", GUION_PY)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["guion"] = modulo
    spec.loader.exec_module(modulo)
    return modulo.leer(Path(ruta))


def parrafos(escena):
    return [p.strip() for p in re.split(r"\n\s*\n", escena.texto) if p.strip()]


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("guion")
    a.add_argument("--modelos", required=True, type=Path)
    a.add_argument("--salida", required=True, type=Path)
    a = a.parse_args()

    import numpy as np
    import soundfile as sf
    from kokoro_onnx import Kokoro

    voz = Kokoro(str(a.modelos / "kokoro-v1.0.onnx"), str(a.modelos / "voices-v1.0.bin"))
    sr = 24000
    silencio = lambda s: np.zeros(int(sr * s), np.float32)
    trozos, marcas = [silencio(.4)], []
    for escena in leer_guion(a.guion).escenas:
        inicio = sum(map(len, trozos)) / sr
        if not marcas or escena.intencion == "seccion":
            marcas.append((inicio, escena.meta.get("titulo", escena.titulo) if marcas else "Apertura"))
        if escena.intencion == "seccion":
            trozos.append(silencio(1.0))
        for p in parrafos(escena):
            audio, tasa = voz.create(decir(p), voice="em_alex", speed=.95, lang="es-419")
            assert tasa == sr
            trozos += [audio, silencio(8.0 if "Tienes ocho segundos" in p else .55)]
        trozos.append(silencio(1.0 if escena.intencion == "seccion" else .7))
        print(escena.id, flush=True)

    todo = np.concatenate(trozos)
    fin = len(todo) / sr / TEMPO
    marcas = [(t / TEMPO, titulo) for t, titulo in marcas]
    meta = [";FFMETADATA1", f"title={a.salida.stem}", "artist=Voz sintética de prueba"]
    for i, (inicio, titulo) in enumerate(marcas):
        termina = marcas[i + 1][0] if i + 1 < len(marcas) else fin
        meta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int((inicio if i else 0) * 1000)}",
                 f"END={int(termina * 1000)}", f"title={titulo}"]
    with tempfile.TemporaryDirectory() as tmp:
        wav, ffmeta = Path(tmp) / "voz.wav", Path(tmp) / "capitulos.txt"
        sf.write(wav, todo, sr)
        ffmeta.write_text("\n".join(meta) + "\n", encoding="utf-8")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-i", str(ffmeta),
                        "-map_metadata", "1", "-map_chapters", "1", "-af", f"atempo={TEMPO},loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-ar", "44100", "-b:a", "96k", str(a.salida)], check=True)
    print(f"{a.salida}: {int(fin // 60)} min {int(fin % 60)} s, {len(marcas)} capítulos")


if __name__ == "__main__":
    main()
