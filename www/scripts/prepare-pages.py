
from pathlib import Path
import shutil
import re

# Diretório principal do projeto
ROOT = Path(__file__).resolve().parent.parent

DIST = ROOT / "dist"
WWW = ROOT / "www"
BASE = "/Gabriel-TV-F1"

# Arquivos e pastas ignorados
IGNORE = shutil.ignore_patterns(
    ".git",
    ".github",
    "dist",
    "www",
    "node_modules",
    ".vercel",
    "__pycache__"
)

# 1. Sincroniza todo o projeto com www
if WWW.exists():
    shutil.rmtree(WWW)

shutil.copytree(
    ROOT,
    WWW,
    ignore=IGNORE
)

print("Todos os arquivos foram sincronizados com www!")

# 2. Remove a pasta dist anterior
if DIST.exists():
    shutil.rmtree(DIST)

# 3. Copia o projeto para dist
shutil.copytree(
    ROOT,
    DIST,
    ignore=IGNORE
)

# 4. Corrige caminhos absolutos nos arquivos publicados
pattern = re.compile(
    r"""(?P<prefix>["'(])/(?P<path>(?:css|img|html|js)/)"""
)

for ext in (".html", ".css", ".js"):
    for file in DIST.rglob(f"*{ext}"):
        content = file.read_text(encoding="utf-8")

        content = pattern.sub(
            lambda m: (
                m.group("prefix")
                + BASE
                + "/"
                + m.group("path")
            ),
            content
        )

        file.write_text(content, encoding="utf-8")

print("Caminhos adaptados:", BASE)
print("Processo finalizado com sucesso!")
