#!/usr/bin/env python3
"""Confere se os links relativos dos arquivos .md apontam para arquivos que existem.

Uso: python3 scripts/checar_links.py [pasta]
Ignora links externos (http, mailto), âncoras puras e placeholders com '<'.
"""
import pathlib
import re
import sys

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def main(args):
    raiz = pathlib.Path(args[0] if args else ".")
    quebrados = 0
    for md in sorted(raiz.rglob("*.md")):
        if ".git" in md.parts:
            continue
        texto = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for alvo in LINK.findall(texto):
            if alvo.startswith(("http://", "https://", "mailto:", "#")) or "<" in alvo:
                continue
            caminho = (md.parent / alvo.split("#", 1)[0]).resolve()
            if not caminho.exists():
                quebrados += 1
                print(f"{md}: link quebrado -> {alvo}")
    print("REPROVADO" if quebrados else "OK: links relativos resolvem")
    return 1 if quebrados else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
