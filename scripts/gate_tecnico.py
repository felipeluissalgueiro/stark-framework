#!/usr/bin/env python3
"""Gate técnico determinístico do system design G4 (docs/SYSTEM-DESIGN-G4.md).

Uso:
  python3 scripts/gate_tecnico.py --modelos                  confere os modelos deste template
  python3 scripts/gate_tecnico.py <pasta-do-cliente>         confere o que o LLM do Framework gerou
  python3 scripts/gate_tecnico.py apps/<id>                  confere um app só (também aceita --app <pasta>)

A pasta do cliente é a pasta de trabalho (ex.: rascunho/<cliente>) ou o repo do cliente.
Pasta sem nada reconhecível para validar é REPROVADA (nunca OK por omissão).

Gate técnico não é aprovação de publicação, merge ou deploy.
"""
import pathlib
import re
import subprocess
import sys

COMUNS = ["Fatos e fontes", "Hipóteses", "Lacunas"]
APP_DOCS = {
    "01-briefing": ["Contexto", "Problema", "Solução proposta"] + COMUNS,
    "02-prd": ["Objetivo", "Usuários", "Jornadas", "Requisitos funcionais", "Requisitos não funcionais",
               "Critérios de aceite", "Fora de escopo"] + COMUNS,
    "03-rfc": ["Proposta"] + COMUNS,
    "04-adr-stack": ["Decisões", "Consequências"] + COMUNS,
}
SKILL = ["Quando usar (gatilho)", "Entradas", "Passo a passo", "Saída verificável", "Limites", "Diagrama"] + COMUNS
DASH = ["Métricas", "Narrativa", "Regras do system design G4"] + COMUNS
FLUXO = ["Etapas", "Handoffs", "Diagrama", "Parada e escalonamento"] + COMUNS
MARCA_PREENCHA = "<preencha"
AREAS_CLIENTE = ["empresa", "processos", "galts", "skills", "rotinas", "fluxos", "apps", "dashboards"]
GALT_CAMPOS = ["Caso recorrente", "Acionamento", "Entradas e fontes", "Resultado", "Papel no cliente",
               "Responde a", "Revisão humana", "Parada / escalonamento", "Limites", "insumos_origem", "hipotese"]
ROTINA = ["1. Identidade", "2. Gatilho", "3. Passos classificados", "4. Envio e efeitos externos", "5. Fluxograma",
          "6. Critérios de pronto", "7. Ligações com as seis categorias"] + COMUNS
ROTINA_CAMPOS = ["Problema escrito", "Galt responsável"]
ROTINA_FORA = {"README.md", "catalogo.md", "NA.md", "TEMPLATE-ROTINA.md", "DECISAO-LLM-OU-WORKFLOW.md"}
SEGREDO = re.compile(r"(ghp_|github_pat_|sk-[A-Za-z0-9]{16,}|xox[bpae]-|AKIA[0-9A-Z]{12,}|-----BEGIN [A-Z ]*PRIVATE KEY|VITE_[A-Z_]*(KEY|TOKEN|SECRET))")


def titulos(texto):
    return {m.strip() for m in re.findall(r"^#{2,3}\s+(.+?)\s*$", texto, re.M)}


def exigir(arq, texto, lista, problemas):
    t = titulos(texto)
    for x in lista:
        if not any(h.startswith(x) for h in t):
            problemas.append(f"{arq}: falta a seção '{x}'")


def eh_pasta_de_app(pasta):
    """Pasta de um app: está dentro de apps/ ou tem os arquivos 00-LEIA-ME / 01..04 do padrão."""
    if pasta.resolve().parent.name == "apps":
        return True
    return any(f.name.startswith(("00-LEIA-ME", "01-briefing", "02-prd", "03-rfc", "04-adr")) for f in pasta.glob("*.md"))


def conferir_rotina(arq, problemas):
    texto = arq.read_text(encoding="utf-8")
    exigir(arq, texto, ROTINA, problemas)
    for c in ROTINA_CAMPOS:
        if f"**{c}" not in texto:
            problemas.append(f"{arq}: falta o campo '{c}'")


def rotinas_da_pasta(pasta):
    if not pasta.is_dir():
        return []
    return [f for f in sorted(pasta.rglob("*.md")) if f.name not in ROTINA_FORA]


def conferir_app(pasta, problemas, modelo=False):
    arquivos = {f.name: f for f in pasta.glob("*.md")}
    for prefixo, lista in APP_DOCS.items():
        achados = [f for n, f in arquivos.items() if n.startswith(prefixo)]
        if not achados:
            problemas.append(f"{pasta}: falta {prefixo}*.md")
        for f in achados:
            exigir(f, f.read_text(encoding="utf-8"), lista, problemas)
    if not any(n.startswith("00-LEIA-ME") for n in arquivos):
        problemas.append(f"{pasta}: falta 00-LEIA-ME.md")
    prd = [f for n, f in arquivos.items() if n.startswith("02-prd")]
    for f in prd:
        t = f.read_text(encoding="utf-8")
        if "@g4ai/ds" not in t or "RNF-DS" not in t:
            problemas.append(f"{f}: falta o RNF-DS com @g4ai/ds")
        if "RNF-SEG" not in t:
            problemas.append(f"{f}: falta o RNF-SEG (sem credencial no código)")


def conferir_segredos(raiz, problemas):
    for f in raiz.rglob("*"):
        if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".json", ".yaml", ".yml", ".ts", ".tsx", ".js", ".mjs", ".py", ".env"}:
            if f.name in ("gate_tecnico.py",):
                continue
            if SEGREDO.search(f.read_text(encoding="utf-8", errors="ignore")):
                problemas.append(f"{f}: possível credencial (valor não exibido)")


MARCADOR_MOLDE = ".g4-molde"  # arquivo na raiz do template; o repo do cliente não o tem


def eh_repo_molde(raiz):
    """Repo molde = a raiz validada tem o marcador `.g4-molde` (explícito; ter `templates/` não basta)."""
    return (pathlib.Path(raiz) / MARCADOR_MOLDE).is_file()


def _partes_relativas(f, raiz):
    try:
        return f.resolve().relative_to(pathlib.Path(raiz).resolve()).parts
    except ValueError:
        return (f.name,)


def eh_arquivo_de_molde(f, raiz, repo_molde=False):
    """Moldes do template: `_modelo*`, `TEMPLATE-*`, `*-modelo.md`, NA.md e afins, sempre ignorados.
    README.md, catalogo.md e exemplos/ só são ignorados quando o repo validado é o molde (marcador `.g4-molde`);
    no repo do cliente, README.md, catalogo.md e exemplos/ com <preencha> reprovam.
    O caminho é relativo à raiz validada (uma pasta 'exemplos' acima da raiz não conta)."""
    n = f.name
    if (n == "NA.md" or n.startswith("_modelo") or n.startswith("TEMPLATE-") or n.endswith("-modelo.md")
            or n == "formulario-modelo.md" or n == "DECISAO-LLM-OU-WORKFLOW.md"):
        return True
    if repo_molde and (n in ("README.md", "catalogo.md") or "exemplos" in _partes_relativas(f, raiz)):
        return True
    return False


def conferir_preencha_cliente(raiz, problemas):
    """No cliente, nenhum campo pode ficar com <preencha> nas áreas da cobertura (preencher ou marcar <lacuna: ...>)."""
    repo_molde = eh_repo_molde(raiz)
    for area in AREAS_CLIENTE:
        pasta = raiz / area
        if not pasta.is_dir():
            continue
        for f in sorted(pasta.rglob("*.md")):
            if eh_arquivo_de_molde(f, raiz, repo_molde):
                continue
            if MARCA_PREENCHA in f.read_text(encoding="utf-8", errors="ignore"):
                problemas.append(f"{f}: campo com {MARCA_PREENCHA}> (preencher ou marcar <lacuna: ...>)")


def mermaid(raiz, pastas, problemas):
    alvos = [str(raiz / p) for p in pastas if (raiz / p).exists()]
    if not alvos:
        return
    script = pathlib.Path(__file__).with_name("validar_mermaid.py")
    r = subprocess.run([sys.executable, str(script), *alvos], capture_output=True, text=True)
    if r.returncode != 0:
        problemas.extend(l for l in r.stdout.splitlines() if l and l != "REPROVADO")


def modelos(raiz):
    p = []
    conferir_app(raiz / "templates/apps/app-builder", p, modelo=True)
    exigir("templates/skills/_modelo/SKILL.md", (raiz / "templates/skills/_modelo/SKILL.md").read_text(encoding="utf-8"), SKILL, p)
    exigir("templates/dashboards/_modelo.md", (raiz / "templates/dashboards/_modelo.md").read_text(encoding="utf-8"), DASH, p)
    exigir("templates/fluxos/_modelo.md", (raiz / "templates/fluxos/_modelo.md").read_text(encoding="utf-8"), FLUXO, p)
    for g in sorted((raiz / "galts").glob("*.md")):
        if g.name in ("README.md", "NA.md"):
            continue
        gm = g.read_text(encoding="utf-8")
        for c in GALT_CAMPOS:
            if f"**{c}" not in gm:
                p.append(f"{g.relative_to(raiz)}: falta o campo '{c}'")
    for rt in rotinas_da_pasta(raiz / "rotinas"):
        conferir_rotina(rt, p)
    exigir("rotinas/construcao/TEMPLATE-ROTINA.md", (raiz / "rotinas/construcao/TEMPLATE-ROTINA.md").read_text(encoding="utf-8"), ROTINA, p)
    mermaid(raiz, ["templates", "processos", "framework"], p)
    conferir_segredos(raiz, p)
    return p


def app_unico(pasta):
    """Valida um app sozinho (apps/<id>), como manda templates/apps/app-builder/00-LEIA-ME-modelo.md."""
    p = []
    if not pasta.is_dir():
        return [f"{pasta}: pasta do app não encontrada"]
    conferir_app(pasta, p)
    for f in sorted(pasta.glob("*.md")):
        if MARCA_PREENCHA in f.read_text(encoding="utf-8", errors="ignore"):
            p.append(f"{f}: campo com {MARCA_PREENCHA}> (preencher ou marcar <lacuna: ...>)")
    mermaid(pasta, ["."], p)
    conferir_segredos(pasta, p)
    return p


def cliente(raiz):
    p = []
    validado = 0
    apps = [a for a in sorted((raiz / "apps").glob("*")) if a.is_dir()] if (raiz / "apps").is_dir() else []
    for app in apps:
        conferir_app(app, p)
        validado += 1
    for s in sorted((raiz / "skills").rglob("SKILL.md")) if (raiz / "skills").is_dir() else []:
        exigir(s, s.read_text(encoding="utf-8"), SKILL, p)
        validado += 1
    for d in sorted((raiz / "dashboards").glob("*.md")) if (raiz / "dashboards").is_dir() else []:
        if d.name in ("README.md", "NA.md"):
            continue
        t = d.read_text(encoding="utf-8")
        validado += 1
        exigir(d, t, DASH, p)
        if "@g4ai/ds" not in t:
            p.append(f"{d}: dashboard sem @g4ai/ds")
    for f in sorted((raiz / "fluxos").glob("*.md")) if (raiz / "fluxos").is_dir() else []:
        if f.name not in ("README.md", "NA.md"):
            exigir(f, f.read_text(encoding="utf-8"), FLUXO, p)
            validado += 1
    for g in sorted((raiz / "galts").glob("*.md")) if (raiz / "galts").is_dir() else []:
        if g.name in ("README.md", "_modelo.md", "NA.md"):
            continue
        t = g.read_text(encoding="utf-8")
        validado += 1
        for c in GALT_CAMPOS:
            if f"**{c}" not in t:
                p.append(f"{g}: falta o campo '{c}'")
    for rt in rotinas_da_pasta(raiz / "rotinas"):
        conferir_rotina(rt, p)
        validado += 1
    if not validado:
        p.append(f"{raiz}: nada para validar (nenhum app, skill, dashboard, fluxo, Galt ou rotina); "
                 "gate não pode dar OK por omissão. Se a pasta é de um app, passe apps/<id>")
    conferir_preencha_cliente(raiz, p)
    mermaid(raiz, ["processos", "skills", "fluxos", "apps", "dashboards", "rotinas"], p)
    conferir_segredos(raiz, p)
    return p


def main(args):
    if not args:
        print(__doc__)
        return 2
    if args[0] == "--modelos":
        raiz = pathlib.Path(__file__).resolve().parent.parent
        problemas = modelos(raiz)
    elif args[0] == "--app" or (len(args) == 1 and pathlib.Path(args[0]).is_dir() and eh_pasta_de_app(pathlib.Path(args[0]))):
        if args[0] == "--app" and len(args) != 2:
            print(__doc__)
            return 2
        problemas = app_unico(pathlib.Path(args[-1]))
    else:
        raiz = pathlib.Path(args[0])
        problemas = cliente(raiz) if raiz.is_dir() else [f"{raiz}: pasta não encontrada"]
    for x in problemas:
        print(f"- {x}")
    print("GATE TÉCNICO: REPROVADO" if problemas else "GATE TÉCNICO: OK (não é aprovação de publicação)")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
