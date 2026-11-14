
from pathlib import Path
import shutil
import re

BASE = "Gabriel-TV-F1"
ROOT = Path.cwd()
DIST = ROOT / "dist"

# Limpa a publicação anterior
if DIST.exists():
    shutil.rmtree(DIST)

# Copia o projeto sem alterar os arquivos originais
shutil.copytree(
    ROOT,
    DIST,
    ignore=shutil.ignore_patterns(
        ".git",
        ".github",
        "dist",
        "node_modules",
        ".vercel"
    )
)

# Adapta os caminhos absolutos somente na cópia publicada
pattern = re.compile(
    r"""(["'(])/(?!/|Gabriel-TV-F1/)"""
)

for extension in (".html", ".css", ".js"):
    for file in DIST.rglob(f"*{extension}"):
        content = file.read_text(encoding="utf-8")

        content = pattern.sub(
            rf"\1/{BASE}/",
            content
        )

        file.write_text(content, encoding="utf-8")

print("Projeto preparado para o GitHub Pages!")
