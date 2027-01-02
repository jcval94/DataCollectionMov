"""La correspondencia entre versiones de un proyecto y la carpeta de su episodio."""
import importlib.util
import json
from pathlib import Path

import pytest


@pytest.fixture
def obs(monkeypatch, tmp_path):
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    ruta = Path(__file__).parents[1] / "scripts/episodios_obs/observar.py"
    spec = importlib.util.spec_from_file_location("observar_prueba", ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    (tmp_path / "media/ejemplo").mkdir(parents=True)
    return modulo


def test_una_version_nueva_graba_en_el_mismo_episodio(obs, tmp_path):
    obs.registrar("Ejemplo v004", "ejemplo", tmp_path / "base", tmp_path / "media")
    aliases = json.loads((tmp_path / "base/episodios.json").read_text(encoding="utf-8"))
    assert obs.directorio("Ejemplo v004", tmp_path / "media", aliases) == tmp_path / "media/ejemplo/grabaciones/obs"
    assert [p.name for p in (tmp_path / "media").iterdir()] == ["ejemplo"]


def test_no_inventa_episodios_ni_cambia_lo_guardado(obs, tmp_path):
    with pytest.raises(ValueError):
        obs.registrar("Ejemplo v004", "otro", tmp_path / "base", tmp_path / "media")
    obs.registrar("Ejemplo v004", "ejemplo", tmp_path / "base", tmp_path / "media")
    (tmp_path / "media/otro").mkdir()
    with pytest.raises(ValueError):
        obs.registrar("Ejemplo v004", "otro", tmp_path / "base", tmp_path / "media")
