#!/usr/bin/env python3
"""Confere os blocos Mermaid dos arquivos .md (regras do system design G4).

Uso: python3 scripts/validar_mermaid.py <arquivo-ou-pasta> [...]
Regras: começa com 'flowchart TD' ou 'flowchart LR'; sem 'click', links (http), HTML (<tag>) nem diretivas '%%{'.
Também exige que todo arquivo em processos/ (exceto README e formulário) tenha pelo menos um bloco Mermaid.
"""
import pathlib
import re
import sys

BLOCO = re.compile(r"```mermaid\n(.*?)```", re.S)
HTML = re.compile(r"<\s*/?\s*[a-zA-Z][^>]*>")


def conferir(caminho):
    texto = caminho.read_text(encoding="utf-8")
    problemas = []
    blocos = BLOCO.findall(texto)
    exige = "processos" in caminho.parts and caminho.name not in ("README.md", "formulario-modelo.md")
    if exige and not blocos:
        problemas.append("processo sem diagrama Mermaid")
    for n, b in enumerate(blocos, 1):
        linhas = [l.strip() for l in b.strip().splitlines() if l.strip()]
        if not linhas or linhas[0] not in ("flowchart TD", "flowchart LR"):
            problemas.append(f"bloco {n}: deve começar com 'flowchart TD' ou 'flowchart LR'")
        if re.search(r"^\s*click\b", b, re.M):
            problemas.append(f"bloco {n}: 'click' não permitido")
        if "http://" in b or "https://" in b:
            problemas.append(f"bloco {n}: link não permitido")
        if "%%{" in b:
            problemas.append(f"bloco {n}: diretiva %%{{ }}%% não permitida")
        if HTML.search(b):
            problemas.append(f"bloco {n}: HTML não permitido")
    return problemas


def main(args):
    if not args:
        print(__doc__)
        return 2
    arquivos = []
    for a in args:
        p = pathlib.Path(a)
        arquivos += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    falhou = False
    for arq in arquivos:
        for prob in conferir(arq):
            falhou = True
            print(f"{arq}: {prob}")
    print("REPROVADO" if falhou else f"OK: {len(arquivos)} arquivo(s)")
    return 1 if falhou else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
