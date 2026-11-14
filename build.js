
const fs = require("fs");
const path = require("path");

const origem = __dirname;
const destino = path.join(origem, "www");

const ignorar = [
    "node_modules",
    "android",
    "www",
    ".git",
    ".github"
];

function copiar(origem, destino) {
    fs.mkdirSync(destino, { recursive: true });

    for (const item of fs.readdirSync(origem)) {
        if (ignorar.includes(item)) continue;

        const caminhoOrigem = path.join(origem, item);
        const caminhoDestino = path.join(destino, item);

        const stat = fs.statSync(caminhoOrigem);

        if (stat.isDirectory()) {
            copiar(caminhoOrigem, caminhoDestino);
        } else {
            fs.copyFileSync(caminhoOrigem, caminhoDestino);
        }
    }
}

if (fs.existsSync(destino)) {
    fs.rmSync(destino, { recursive: true, force: true });
}

copiar(origem, destino);

console.log("Projeto copiado para www com sucesso!");
