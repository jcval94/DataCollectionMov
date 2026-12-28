# Reproducción del corte

Origen privado del autor, `Bob_Ross_Guion_JC(1).md`. Para recuperar el entregable basta el archivo versionado `guion.md`. Para repetir la separación sobre el original, desde esta carpeta, en Python 3.12 o superior:

```python
from pathlib import Path
from hashlib import sha256
import re

s = Path("Bob_Ross_Guion_JC(1).md").read_text(encoding="utf-8-sig")
cuerpo, marca, notas = s.partition("\n---\n")
assert marca and notas.lstrip().startswith("# Aclaraciones y fuentes")
assert re.findall(r"^\*\*(\d+)\*\*$", cuerpo, re.M) == list(map(str, range(1, 19)))
assert "## Créditos" in cuerpo
b = (cuerpo.rstrip() + "\n").encode("utf-8")
assert sha256(b).hexdigest() == "91d128790e8c6bed29cf3ddbe9d6f903afd1530312af268739734a0585d17741"
assert Path("guion.md").read_text(encoding="utf-8").encode("utf-8") == b
```

Desde raíz con el árbol en LF:

```sh
python discovery_labs/packages/guion/cadena.py discovery_labs/episodes/bob-ross/storytelling/antefuturo/cadena.json --estricto
```

El registro empieza en la entrega humana. El guion está en el formato del autor. No se infieren ejecuciones de modelos, fuentes aprobadas ni una relación automática con el borrador anterior. Los cambios de texto posteriores exigen una nueva revisión de JC y volver a comprobar las anclas de montaje.
