
from pathlib import Path
import shutil
import re

ROOT = Path(__file__).resolve().parent.parent
WWW = ROOT / "www"

BASE = "/Gabriel-TV-F1"

# Pastas e arquivos que não devem ir para www
IGNORAR = {
    ".git",
    ".github",
    ".vercel",
    "node_modules",
    "www",
    "dist",
    "android",
    "scripts",
    "__pycache__",
    ".idea",
    ".gradle",
    "package.json",
    "package-lock.json",
    "capacitor.config.ts",
    "capacitor.config.json"
}

def sincronizar(origem, destino):
    destino.mkdir(parents=True, exist_ok=True)

    for item in origem.iterdir():

        if item.name in IGNORAR:
            continue

        destino_item = destino / item.name

        try:
            if item.is_dir():
                shutil.copytree(
                    item,
                    destino_item,
                    dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns(
                        ".git",
                        "node_modules",
                        "__pycache__"
                    )
                )

            elif item.is_file():
                shutil.copy2(item, destino_item)

        except OSError as erro:
            print(f"Não foi possível copiar {item}: {erro}")


# Sincroniza raiz com www
sincronizar(ROOT, WWW)

# Corrige caminhos absolutos
pattern = re.compile(
    r"""(?P<prefix>["'(])/(?P<path>(?:css|img|html|js)/)"""
)

for ext in (".html", ".css", ".js"):
    for arquivo in WWW.rglob(f"*{ext}"):

        try:
            conteudo = arquivo.read_text(encoding="utf-8")

            conteudo = pattern.sub(
                lambda m: (
                    m.group("prefix")
                    + BASE
                    + "/"
                    + m.group("path")
                ),
                conteudo
            )

            arquivo.write_text(
                conteudo,
                encoding="utf-8"
            )

        except (OSError, UnicodeDecodeError) as erro:
            print(f"Erro ao processar {arquivo}: {erro}")

print("================================")
print("SINCRONIZAÇÃO CONCLUÍDA!")
print("Origem:", ROOT)
print("Destino:", WWW)
print("Base:", BASE)
print("================================")
