"""Transcribe el audio con Whisper local y lo compara con el guion, para encontrar frases perdidas.

    python oir.py ../guion.md borrador.mp3 --modelo CARPETA/sherpa-onnx-whisper-base

No sustituye escucharlo: cifras y nombres en inglés suelen salir como diferencias.
"""
import argparse, difflib, re, subprocess, tempfile, unicodedata
from pathlib import Path

from voz import decir, leer_guion, parrafos


def palabras(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    return re.findall(r"\w+", s)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("guion")
    a.add_argument("audio")
    a.add_argument("--modelo", required=True, type=Path)
    a = a.parse_args()

    import numpy as np
    import sherpa_onnx
    import soundfile as sf

    base = str(a.modelo / "base-")
    r = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=base + "encoder.int8.onnx", decoder=base + "decoder.int8.onnx",
        tokens=base + "tokens.txt", language="es", num_threads=2)
    with tempfile.TemporaryDirectory() as tmp:
        wav = str(Path(tmp) / "a.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.audio, "-ac", "1", "-ar", "16000", wav],
                       check=True)
        audio, sr = sf.read(wav, dtype="float32")

    # Cortar en silencios, sin pasar mucho de 28 s por tramo.
    w = int(.05 * sr)
    callado = [np.abs(audio[i:i + w]).max() < .006 for i in range(0, len(audio), w)]
    tramos, inicio, racha = [], None, 0
    for i, x in enumerate(callado):
        if x:
            racha += 1
        else:
            inicio, racha = i if inicio is None else inicio, 0
        if inicio is not None and (racha >= 9 or (i - inicio >= 560 and racha >= 3)):
            tramos.append((inicio * w, (i + 1) * w))
            inicio = None
    if inicio is not None:
        tramos.append((inicio * w, len(audio)))

    oido = []
    for x, y in tramos:
        s = r.create_stream()
        s.accept_waveform(sr, audio[x:y])
        r.decode_stream(s)
        oido.append(s.result.text)

    esperado = palabras(" ".join(decir(p) for e in leer_guion(a.guion).escenas for p in parrafos(e)))
    real = palabras(" ".join(oido))
    m = difflib.SequenceMatcher(None, esperado, real, autojunk=False)
    print(f"{len(tramos)} tramos; coincide {sum(b.size for b in m.get_matching_blocks()) / len(esperado):.1%}")
    for op, i, j, k, l in m.get_opcodes():
        if op != "equal" and (j - i >= 4 or l - k >= 5):
            print(op, "| guion:", " ".join(esperado[i:j]), "| oído:", " ".join(real[k:l]))


if __name__ == "__main__":
    main()
