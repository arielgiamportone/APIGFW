"""El manifiesto portal.yaml debe decir la verdad: versión del CHANGELOG y métodos de los clientes."""
import ast
import re
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
M = yaml.safe_load((RAIZ / "portal.yaml").read_text(encoding="utf-8"))


def test_version_es_la_ultima_del_changelog():
    versiones = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    assert versiones and M["version"] == versiones[0]


def test_metodos_declarados_existen():
    for c in M["interfaces"]["cliente_python"]:
        arbol = ast.parse((RAIZ / c["modulo"]).read_text(encoding="utf-8"))
        clase = next(n for n in arbol.body if isinstance(n, ast.ClassDef) and n.name == c["clase"])
        definidos = {n.name for n in clase.body if isinstance(n, ast.FunctionDef)}
        assert set(c["metodos"]) <= definidos, set(c["metodos"]) - definidos
