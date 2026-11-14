
from pathlib import Path
import shutil
import re

ROOT = Path.cwd()
DIST = ROOT / "dist"
BASE = "/Gabriel-TV-F1"

# Remove a pasta dist anterior
if DIST.exists():
    shutil.rmtree(DIST)

# Copia os arquivos do projeto para dist
shutil.copytree(
    ROOT,
    DIST,
    ignore=shutil.ignore_patterns(
        ".git",
        ".github",
        "dist",
        "node_modules",
        ".vercel",
        "__pycache__"
    )
)

# Corrige caminhos absolutos nos arquivos publicados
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
