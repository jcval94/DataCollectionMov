"""Comprueba la revisión elegida, sin abrir una votación. Salidas solo locales."""
import argparse
import json
import sys
from pathlib import Path

PAQUETE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PAQUETE))
from adl_empaque import dibujo, entrada, reglas
from adl_empaque.comun import RAIZ, leer_json, segundo_de, duracion

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("salida", type=Path)
    args = parser.parse_args()
    ficha = PAQUETE / "pilotos/bob-ross-antefuturo.json"
    f = leer_json(ficha)
    e = entrada.congelar(RAIZ / f["ruta"], args.salida / "entrada", ficha)
    _, g = entrada.abrir(args.salida / "entrada")
    control = leer_json(Path(__file__).with_name("antefuturo-control.json"))
    par = control["par"]
    fila = reglas.revisar(e, g, [par])[0]
    r = dibujo.dibujar_bocetos({"autor": "control-jake", "piezas": {par["id"]: control["boceto"]}},
                               [par], args.salida / "control")
    central = segundo_de(g, "¿Se puede predecir la creatividad de una persona?")
    informe = {"guion_sha256": e["sha256"], "locucion_s_estimada": duracion(g), "pregunta_explicita_s": central,
               "control": fila, "dibujo": r, "estado": "diagnóstico, no voto ni aprobación"}
    (args.salida / "diagnostico.json").write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(informe, ensure_ascii=False, indent=2))
    return int(central is None or central <= reglas.APERTURA_S or bool(fila["errores"] or r["errores"] or any(p["errores"] for p in r["piezas"])))

if __name__ == "__main__":
    raise SystemExit(main())
