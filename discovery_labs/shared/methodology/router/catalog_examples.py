"""Consulta local, por función, de los originales de JC. No abre la clave de evaluación."""

import re
import subprocess
from pathlib import Path

from catalog import HERE

ROOT = HERE.parents[3]
REVISION = "6412f359725446b7f74f68a46d01d1e7dbe0a422"
BLOB = "7a7470240f6cfd3c7418bc9b084f3268cc28c9a1"
INDEX = "discovery_labs/shared/editorial/README.md"
SOURCE = f"https://github.com/jcval94/DataCollectionMov/blob/{REVISION}/{INDEX}"
FUNCTIONS = {"explicacion": "JC-001", "transicion": "JC-002"}


def read_index(root: Path = ROOT) -> str:
    """Prefer the tracked index, falling back to the reviewed PR before integration."""
    cmd = ["git", "-C", str(root)]
    for revision in ("HEAD", REVISION):
        probe = subprocess.run(
            [*cmd, "rev-parse", "--verify", "--quiet", f"{revision}:{INDEX}"],
            capture_output=True,
            check=False,
        )
        if probe.returncode:
            continue
        if probe.stdout.decode().strip() != BLOB:
            raise ValueError(
                "El índice cambió. Revisar autoría y actualizar el pin antes de usarlo."
            )
        return subprocess.check_output([*cmd, "cat-file", "blob", BLOB]).decode("utf8")
    raise ValueError(
        f"Falta el índice de #101. Ejecutar git fetch --depth=1 origin {REVISION}"
    )


def select(functions: tuple[str, ...], *, root: Path = ROOT) -> list[dict]:
    if (
        not functions
        or len(set(functions)) != len(functions)
        or set(functions) - FUNCTIONS.keys()
    ):
        raise ValueError("Función personal sin original verificado o repetida")
    doc = read_index(root)
    direct = doc.split("## Palabras aportadas directamente\n", 1)[1].split("\n## ", 1)[
        0
    ]
    sections = re.split(r"^### (JC-\d{3}) · [^\n]+$", direct, flags=re.MULTILINE)
    if sections[1::2] != list(FUNCTIONS.values()):
        raise ValueError("Revisar estructura de originales")
    result = []
    for function in functions:
        key = FUNCTIONS[function]
        section = sections[sections.index(key) + 1]
        quote = "\n".join(
            line[2:] for line in section.splitlines() if line.startswith("> ")
        )
        if not quote:
            raise ValueError(f"Falta cita directa de {key}")
        result.append(
            {
                "id": key,
                "kind": "jc_original",
                "source": SOURCE,
                "function": function,
                "quote": quote,
            }
        )
    return result


def prompt(request: str, examples: list[dict]) -> str:
    """Receive only records from select(). The no-example control leaves the request intact."""
    if not examples:
        return request
    lines = [f"[{e['id']} · {e['function']}] {e['quote']}" for e in examples]
    return (
        request
        + "\n\nReferencias de voz de JC. No son evidencia científica.\n"
        + "\n".join(lines)
    )


if __name__ == "__main__":
    print([item["id"] for item in select(tuple(FUNCTIONS))])
