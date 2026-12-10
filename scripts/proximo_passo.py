#!/usr/bin/env python3
"""Mostra o próximo passo do onboarding guiado (onboarding/ROTEIRO.md) e registra o avanço.

Uso:
  python3 scripts/proximo_passo.py [pasta]                 mostra o passo atual e a pergunta a fazer
  python3 scripts/proximo_passo.py --iniciar <empresa> [--por "<nome>"]
                                                           cria o estado (no template: rascunho/<empresa>/)
  python3 scripts/proximo_passo.py [pasta] --concluir <n> --por "<nome>" [--decisao "<texto>"]
                                   [--modo guiado|completo] [--situacao concluido|gerado]
                                                           registra o passo <n> e avança
  --json                                                   saída em JSON (para harness)

Contexto (automático): se a raiz tiver `.g4-molde`, é o template e a pasta de trabalho é `rascunho/<empresa>/`
(fora do Git); senão é o repositório do cliente e a pasta de trabalho é a raiz.

Regras (determinísticas):
- O passo atual é o primeiro passo do roteiro sem registro no estado.
- Lockstep: só se conclui o passo atual (não dá para pular passo).
- Passo de área (3 a 10) só conclui se `scripts/cobertura.py` der a área como coberta, coberta com lacunas
  ou N/A justificado. Se uma área registrada voltar a reprovar, o passo é reaberto.
- Passo 2 exige `insumos/` com ao menos um arquivo e insumos consistentes: tipos citados nas tabelas de
  `insumos/README.md` entre os válidos (venda, onboarding, aprofundamento, process_ai, formulario_processos, entrevista);
  entrevista presente no inventário exige `insumos/entrevista-<AAAA-MM-DD>.md` com quem respondeu e data e hora com fuso,
  e o arquivo de entrevista exige a linha no inventário. Passo 11 exige cobertura sem FALTA.
- `--iniciar` num repositório que já tem áreas cobertas marca essas áreas como "retomada".
- Python puro, sem dependências; nunca grava segredo (só o que é passado nos argumentos).
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ROTEIRO = RAIZ / "onboarding" / "ROTEIRO.md"
MODELO = RAIZ / "onboarding" / "estado.modelo.json"
COBERTURA = RAIZ / "scripts" / "cobertura.py"
NOMES = {"Empresa": "empresa", "Processos do cliente": "processos", "Galts": "galts", "Skills": "skills",
         "Rotinas": "rotinas", "Fluxos de trabalho": "fluxos", "Apps": "apps", "Dashboards": "dashboards"}
COBERTA = {"coberta", "COBERTA COM LACUNAS", "N/A justificado"}
TIPOS_INSUMO = ("venda", "onboarding", "aprofundamento", "process_ai", "formulario_processos", "entrevista")
# Tabelas do inventário de insumos (insumos/README.md): célula com um tipo entre crases.
TOKEN = re.compile(r"(?<!`)`([a-z_]+)`(?!`)")
QUEM_RESPONDEU = re.compile(r"\*\*Quem respondeu[^:*]*:\*\*\s*(.+)")
DATA_ENTREVISTA = re.compile(r"\*\*Data e hora[^:*]*:\*\*\s*(.+)")
DATA_COM_FUSO = re.compile(r"\d{4}-\d{2}-\d{2}.{0,12}\d{1,2}[:h]\d{2}.*\b(BRT|UTC|[+-]\d{2}:?\d{2})\b")
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{1,40}$")
CAMPO = re.compile(r"^- \*\*(.+?):\*\* ?(.*)$")
PASSO = re.compile(r"^## Passo (\d+) · (.+)$")
HIPOTESE = re.compile(r"hipotese\W{0,4}\s*(true|sim)\b|\ba validar\b", re.I)


def e_molde():
    return (RAIZ / ".g4-molde").is_file()


def ler_roteiro():
    passos, atual = [], None
    for linha in ROTEIRO.read_text(encoding="utf-8").splitlines():
        m = PASSO.match(linha)
        if m:
            atual = {"n": int(m.group(1)), "titulo": m.group(2).strip()}
            passos.append(atual)
            continue
        if atual is None:
            continue
        if linha.startswith("## "):
            atual = None
            continue
        c = CAMPO.match(linha)
        if c:
            atual[c.group(1).strip()] = c.group(2).strip()
    for p in passos:
        p["area"] = None if p.get("Área", "—") in ("—", "", "-") else p["Área"]
    return passos


def agora():
    return datetime.datetime.now().astimezone().isoformat(timespec="minutes")


def resolver_pasta(arg):
    """Devolve (pasta ou None, aviso)."""
    if arg:
        return pathlib.Path(arg), None
    if not e_molde():
        return RAIZ, None
    rasc = RAIZ / "rascunho"
    subs = sorted(d for d in rasc.iterdir() if d.is_dir()) if rasc.is_dir() else []
    if not subs:
        return None, None
    if len(subs) == 1:
        return subs[0], None
    nomes = ", ".join(d.name for d in subs)
    return None, f"Há mais de uma pasta de trabalho em rascunho/ ({nomes}). Pergunte qual empresa e rode de novo com a pasta."


def cobertura(pasta):
    if pasta is None or not pasta.is_dir():
        return {}
    cmd = [sys.executable, str(COBERTURA)] + ([] if e_molde() else ["--cliente"]) + [str(pasta)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    res = {}
    for linha in r.stdout.splitlines():
        m = re.match(r"^\[(coberta|COBERTA COM LACUNAS|N/A justificado|FALTA)\] ([^:]+)", linha)
        if m and m.group(2).strip() in NOMES:
            res[NOMES[m.group(2).strip()]] = m.group(1)
    return res


def hipoteses(pasta):
    cont = {}
    for area in NOMES.values():
        d = pasta / area
        n = 0
        if d.is_dir():
            for f in d.rglob("*.md"):
                if f.name.startswith("_modelo") or f.name == "README.md":
                    continue
                if HIPOTESE.search(f.read_text(encoding="utf-8", errors="ignore")):
                    n += 1
        if n:
            cont[area] = n
    return cont


def insumos_ok(pasta):
    d = pasta / "insumos"
    return d.is_dir() and any(f.is_file() and f.stat().st_size > 0 for f in d.rglob("*"))


def _preenchido(valor):
    v = (valor or "").strip()
    return bool(v) and "<" not in v and v.lower() not in ("", "-", "—")


def _texto_celula(c):
    return c.replace("`", "").strip().lower()


def tipos_no_inventario(pasta):
    """Tipos citados no inventário insumos/README.md: (presentes, não presentes, inválidos).

    Lê só tabelas que têm a coluna "Tipo". Nessa coluna, token entre crases que não é tipo válido é inválido.
    Linha com situação `ausente` ou `sem_acesso` conta o tipo como não presente.
    """
    inv = pasta / "insumos" / "README.md"
    presentes, ausentes, invalidos = set(), set(), set()
    if not inv.is_file():
        return presentes, ausentes, invalidos
    col_tipo = col_sit = None
    for linha in inv.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not linha.lstrip().startswith("|"):
            col_tipo = col_sit = None
            continue
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        cabecalho = [_texto_celula(c) for c in celulas]
        if col_tipo is None:
            if "tipo" in cabecalho:
                col_tipo = cabecalho.index("tipo")
                col_sit = next((i for i, c in enumerate(cabecalho) if c.startswith("situa")), None)
            continue
        if all(set(c) <= set("-: ") for c in celulas) or col_tipo >= len(celulas):
            continue
        ausente = col_sit is not None and col_sit < len(celulas) and \
            _texto_celula(celulas[col_sit]) in ("ausente", "sem_acesso", "sem acesso")
        for t in TOKEN.findall(celulas[col_tipo]):
            if t not in TIPOS_INSUMO:
                invalidos.add(t)
                continue
            (ausentes if ausente else presentes).add(t)
    return presentes, ausentes, invalidos


def arquivos_entrevista(pasta):
    d = pasta / "insumos"
    if not d.is_dir():
        return []
    return sorted(f for f in d.rglob("entrevista-*.md") if f.is_file() and not f.name.endswith(".modelo.md"))


def problemas_dos_insumos(pasta):
    """Regras do passo 2 para tipos de insumo (D-09: tipo `entrevista`)."""
    problemas = []
    presentes, _, invalidos = tipos_no_inventario(pasta)
    for t in sorted(invalidos):
        problemas.append(f"insumos/README.md cita o tipo `{t}`, que não existe. Tipos válidos: " + ", ".join(TIPOS_INSUMO))
    arquivos = arquivos_entrevista(pasta)
    if arquivos and "entrevista" not in presentes:
        problemas.append("há " + ", ".join(f"insumos/{f.name}" for f in arquivos)
                         + " mas o inventário insumos/README.md não lista `entrevista` como presente")
    if "entrevista" in presentes and not arquivos:
        problemas.append("o inventário lista `entrevista` como presente, mas falta o arquivo insumos/entrevista-<AAAA-MM-DD>.md")
    for f in arquivos:
        texto = f.read_text(encoding="utf-8", errors="ignore")
        quem = QUEM_RESPONDEU.search(texto)
        if not quem or not _preenchido(quem.group(1)):
            problemas.append(f"insumos/{f.name}: falta 'Quem respondeu (nome e papel)' preenchido")
        data = DATA_ENTREVISTA.search(texto)
        if not data or not DATA_COM_FUSO.search(data.group(1)):
            problemas.append(f"insumos/{f.name}: falta 'Data e hora (com fuso)' preenchida (ex.: 2026-12-09 09:30 BRT)")
    return problemas


def relativo(pasta):
    if pasta is None:
        return None
    r = pasta.resolve()
    if r == RAIZ:
        return "."
    return str(r.relative_to(RAIZ)) if r.is_relative_to(RAIZ) else str(pasta)


def caminho_estado(pasta):
    return pasta / "onboarding" / "estado.json"


def ler_estado(pasta):
    f = caminho_estado(pasta) if pasta else None
    if f and f.is_file():
        return json.loads(f.read_text(encoding="utf-8"))
    return None


def gravar_estado(pasta, estado):
    estado["atualizado_em"] = agora()
    f = caminho_estado(pasta)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def proximo(passos, estado, cob, pasta):
    """Devolve (passo ou None, motivo de reabertura ou None)."""
    feitos = (estado or {}).get("passos", {})
    for p in passos:
        reg = feitos.get(str(p["n"]))
        if not reg:
            return p, None
        if p["area"] and cob.get(p["area"]) not in COBERTA:
            return p, f"o estado registra '{reg.get('situacao')}', mas a cobertura reprova a área agora"
        if p["n"] == 2 and not insumos_ok(pasta):
            return p, "o estado registra o passo, mas insumos/ está vazio"
    return None, None


def nome_empresa(estado, pasta):
    if estado and estado.get("empresa"):
        return estado["empresa"]
    if pasta and not e_molde():
        readme = pasta / "README.md"
        if readme.is_file():
            m = re.search(r"^# .*?[—-]\s*(.+)$", readme.read_text(encoding="utf-8"), re.M)
            if m:
                return m.group(1).strip()
    return "<empresa>"


def pergunta(p, empresa):
    chave = "Pergunta (template)" if e_molde() else "Pergunta (repo do cliente)"
    texto = p.get(chave) or p.get("Pergunta", "")
    return texto.replace("`<empresa>`", f"`{empresa}`").replace("<empresa>", empresa)


def mostrar(passos, pasta, aviso, como_json):
    estado = ler_estado(pasta)
    cob = cobertura(pasta)
    contexto = "template" if e_molde() else "repo do cliente"
    empresa = nome_empresa(estado, pasta)
    if aviso:
        print(aviso)
        return 2
    p, reaberto = proximo(passos, estado, cob, pasta)
    hip = hipoteses(pasta) if pasta and pasta.is_dir() else {}
    saida = {
        "contexto": contexto,
        "pasta_de_trabalho": relativo(pasta),
        "estado": "ausente" if estado is None else str(caminho_estado(pasta).relative_to(pasta)),
        "empresa": empresa, "modo": (estado or {}).get("modo"),
        "cobertura": cob, "hipoteses_ou_a_validar": hip,
        "concluido": p is None,
    }
    if p:
        saida.update({"passo": p["n"], "titulo": p["titulo"], "reaberto": reaberto,
                      "antes_de_perguntar": p.get("O agente faz antes de perguntar"),
                      "pergunta": pergunta(p, empresa), "perguntas_de_apoio": p.get("Perguntas de apoio"),
                      "pronto_quando": p.get("Pronto quando"), "validador": p.get("Validador")})
        if estado is None:
            saida["depois_da_resposta"] = ("python3 scripts/proximo_passo.py --iniciar <empresa> --por \"<nome>\""
                                           if e_molde() else
                                           "python3 scripts/proximo_passo.py --iniciar <empresa> --por \"<nome>\"  (use o identificador curto da empresa)")
        else:
            saida["depois_da_resposta"] = f"python3 scripts/proximo_passo.py {'' if not e_molde() else saida['pasta_de_trabalho'] + ' '}--concluir {p['n']} --por \"<nome>\" --decisao \"<resumo>\""
    if como_json:
        print(json.dumps(saida, ensure_ascii=False, indent=2))
        return 0
    print(f"Contexto: {contexto} | pasta de trabalho: {saida['pasta_de_trabalho'] or '(ainda não existe)'} | estado: {saida['estado']}")
    if estado:
        print(f"Empresa: {empresa} | modo: {estado.get('modo') or '(não escolhido)'}")
    if cob:
        print("Cobertura: " + ", ".join(f"{a} {s}" for a, s in cob.items()))
    if hip:
        print("Hipóteses ou itens 'a validar': " + ", ".join(f"{a} {n}" for a, n in hip.items()))
    if p is None:
        print("Onboarding concluído. Próximos passos: " + ("; ".join(estado.get("proximos_passos") or []) or "ver o estado"))
        return 0
    print()
    print(f"PRÓXIMO PASSO: {p['n']} · {p['titulo']}" + (f"  (reaberto: {reaberto})" if reaberto else ""))
    if saida["antes_de_perguntar"]:
        print(f"Antes de perguntar: {saida['antes_de_perguntar']}")
    print("Pergunta (faça só esta e espere a resposta):")
    print(f"  > {saida['pergunta']}")
    if saida["perguntas_de_apoio"]:
        print(f"Perguntas de apoio (uma por turno, só se faltar fato nos insumos): {saida['perguntas_de_apoio']}")
    print(f"Pronto quando: {saida['pronto_quando']}")
    print(f"Validador: {saida['validador']}")
    print(f"Depois da resposta: {saida['depois_da_resposta']}")
    return 0


def iniciar(passos, slug, por):
    if not SLUG.match(slug or ""):
        print("Identificador inválido: use minúsculas, números e hífen (ex.: acme), sem dado pessoal.")
        return 2
    pasta = RAIZ / "rascunho" / slug if e_molde() else RAIZ
    if ler_estado(pasta):
        print(f"Estado já existe em {caminho_estado(pasta)}: retomando, nada foi sobrescrito.")
        return mostrar(passos, pasta, None, False)
    pasta.mkdir(parents=True, exist_ok=True)
    estado = json.loads(MODELO.read_text(encoding="utf-8"))
    estado.update({"empresa": slug, "contexto": "template" if e_molde() else "cliente", "passos": {}})
    estado["passos"]["0"] = {"situacao": "concluido", "por": por or "<não informado>", "em": agora()}
    cob = cobertura(pasta)
    if insumos_ok(pasta):
        estado["passos"]["2"] = {"situacao": "retomada", "em": agora(), "nota": "insumos/ já tinha arquivos ao criar o estado"}
    for p in passos:
        if p["area"] and cob.get(p["area"]) in COBERTA:
            estado["passos"][str(p["n"])] = {"situacao": "retomada", "em": agora(),
                                             "nota": f"área {cob[p['area']]} no cobertura.py ao criar o estado"}
    prox, _ = proximo(passos, estado, cob, pasta)
    estado["passo_atual"] = prox["n"] if prox else None
    gravar_estado(pasta, estado)
    print(f"Estado criado em {caminho_estado(pasta)}.")
    return mostrar(passos, pasta, None, False)


def concluir(passos, pasta, n, por, decisao, modo, situacao):
    estado = ler_estado(pasta)
    if estado is None:
        print("Sem estado. Rode primeiro: python3 scripts/proximo_passo.py --iniciar <empresa> --por \"<nome>\"")
        return 2
    if not por:
        print("Informe quem respondeu ou decidiu: --por \"<nome>\". O agente não deduz decisão humana.")
        return 2
    cob = cobertura(pasta)
    atual, _ = proximo(passos, estado, cob, pasta)
    if atual is None:
        print("Onboarding já concluído.")
        return 0
    if n != atual["n"]:
        print(f"Lockstep: o passo atual é {atual['n']} · {atual['titulo']}. Conclua esse antes (não dá para pular).")
        return 1
    if n == 1:
        if modo not in ("guiado", "completo"):
            print("Passo 1 exige --modo guiado ou --modo completo.")
            return 1
        estado["modo"] = modo
        decisao = decisao or f"modo {modo}"
    if n == 2 and not insumos_ok(pasta):
        print("insumos/ está vazio: registre ao menos um documento, a entrevista ou a lacuna com motivo em insumos/README.md.")
        return 1
    if n == 2:
        problemas = problemas_dos_insumos(pasta)
        if problemas:
            print("Passo 2 não fecha: problemas nos insumos (tipos e entrevista):")
            for pb in problemas:
                print(f"    - {pb}")
            return 1
    if atual["area"] and cob.get(atual["area"]) not in COBERTA:
        print(f"A área '{atual['area']}' ainda não passa na cobertura ({cob.get(atual['area'], 'sem resultado')}). "
              "Rode python3 scripts/cobertura.py e corrija antes de concluir.")
        return 1
    if n == 11 and any(s not in COBERTA for s in cob.values()):
        print("Passo 11 exige cobertura sem FALTA em todas as áreas.")
        return 1
    estado["passos"][str(n)] = {"situacao": situacao, "por": por, "em": agora()}
    if decisao:
        estado["decisoes"].append({"passo": n, "decisao": decisao, "quem": por, "quando": agora()})
    prox, _ = proximo(passos, estado, cob, pasta)
    estado["passo_atual"] = prox["n"] if prox else None
    estado["concluido"] = prox is None
    gravar_estado(pasta, estado)
    print(f"Passo {n} registrado ({situacao}, por {por}).")
    return mostrar(passos, pasta, None, False)


def main(argv):
    ap = argparse.ArgumentParser(description="Próximo passo do onboarding guiado.", add_help=True)
    ap.add_argument("pasta", nargs="?")
    ap.add_argument("--iniciar", metavar="EMPRESA")
    ap.add_argument("--concluir", type=int, metavar="N")
    ap.add_argument("--por")
    ap.add_argument("--decisao")
    ap.add_argument("--modo", choices=["guiado", "completo"])
    ap.add_argument("--situacao", choices=["concluido", "gerado"], default="concluido")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    passos = ler_roteiro()
    if not passos:
        print(f"Roteiro sem passos legíveis: {ROTEIRO}")
        return 2
    if a.iniciar:
        return iniciar(passos, a.iniciar, a.por)
    pasta, aviso = resolver_pasta(a.pasta)
    if a.concluir is not None:
        if pasta is None:
            print(aviso or "Sem pasta de trabalho. Rode --iniciar <empresa> primeiro.")
            return 2
        return concluir(passos, pasta, a.concluir, a.por, a.decisao, a.modo, a.situacao)
    return mostrar(passos, pasta, aviso, a.json)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
