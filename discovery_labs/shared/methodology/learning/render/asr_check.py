"""Optional intelligibility aid. Emits chapter recognition on stdout; not editorial approval."""
import argparse
import json
from pathlib import Path
import subprocess

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("audio", type=Path)
    p.add_argument("receipt", type=Path)
    p.add_argument("model", type=Path, help="unpacked local Spanish Vosk model")
    a = p.parse_args()
    from vosk import Model, KaldiRecognizer, SetLogLevel
    SetLogLevel(-1)
    model = Model(str(a.model))
    receipt = json.loads(a.receipt.read_text(encoding="utf-8"))
    starts = receipt["chapters"]
    results = []
    for i, (title, start) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else receipt["duration"]
        raw = subprocess.check_output(
            ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-i", str(a.audio),
             "-t", str(end - start), "-ar", "16000", "-ac", "1", "-f", "s16le", "-"]
        )
        rec = KaldiRecognizer(model, 16000)
        chunks = []
        for k in range(0, len(raw), 8000):
            if rec.AcceptWaveform(raw[k:k+8000]):
                chunks.append(json.loads(rec.Result())["text"])
        chunks.append(json.loads(rec.FinalResult())["text"])
        results.append({"chapter": title, "recognized": " ".join(x for x in chunks if x)})
    print(json.dumps(results, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
