# Borrador de voz

[Escuchar o descargar](Hacia%20donde%20miraba%20Bob%20Ross%20-%20borrador%201.mp3): 11 min 18 s, cinco capítulos. Es una **voz sintética de prueba** (Kokoro, `em_alex`) para juzgar ritmo e historia. No es la voz de JC ni la del episodio.

**Lee la revisión 1.** La revisión 2 cambia dos frases: ahora dice «La radio pública lo contó años después» en vez de «Annette lo contó años después», y «ella dijo» en vez de «ella le dijo».

## Rehacerlo

Gratis y en tu equipo. Hace falta ffmpeg y, desde esta carpeta:

```bash
python -m pip install -r requirements.txt
python voz.py ../guion.md --modelos CARPETA --salida borrador.mp3
python oir.py ../guion.md borrador.mp3 --modelo CARPETA/sherpa-onnx-whisper-base
```

`CARPETA` queda fuera de Git (más de 300 MB). De [kokoro-onnx, `model-files-v1.0`](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) salen `kokoro-v1.0.onnx` y `voices-v1.0.bin`, con las huellas de `modelos.sha256`. Para `oir.py`, el paquete `sherpa-onnx-whisper-base` de [los modelos de sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models).

## Comprobado y límites

- La receta se corrió desde esta carpeta el 24 de diciembre de 2026 en Linux con Python 3.13. Tardó unos 7 minutos.
- El MP3 guardado se hizo con un comando anterior, sin guardar. La receta repite la voz y el ritmo (mismo largo), pero no el mismo archivo, y coloca los capítulos con más precisión.
- `oir.py` no encontró frases perdidas. Las diferencias son cifras y nombres. Nadie lo ha escuchado entero.
