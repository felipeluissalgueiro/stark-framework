#!/usr/bin/env python3
"""Confere se a pasta de trabalho do cliente cobre todas as áreas (framework/COBERTURA.md).

Uso: python3 scripts/cobertura.py [--molde <checkout-do-template> | --cliente] <pasta-de-trabalho-do-cliente>
Ex.:  python3 scripts/cobertura.py rascunho/<cliente>                 (dentro do template)
      python3 scripts/cobertura.py --molde ../g4-framework-template .  (no repo do cliente, com o template ao lado)
      python3 scripts/cobertura.py --cliente .                         (no repo do cliente, sem o template ao lado)

Modo molde x cliente (detecção automática, pode ser forçada pelas flags):
- O repositório onde o script está é MOLDE se tiver o marcador `.g4-molde` na raiz (arquivo vazio; a pasta `templates/`
  sozinha não define molde). O repo do cliente não o tem: ao criar o repo do cliente, o marcador é removido.
- Se for molde, ele mesmo é a referência de "cópia do molde".
- Se for cliente e houver `--molde <checkout>`, esse checkout é a referência.
- Se for cliente e não houver `--molde`, a comparação com o molde é desligada (as outras regras continuam:
  `<preencha`, estrutura mínima, conteúdo, lacuna explícita) e o script avisa isso na saída.

Regras (determinísticas):
- Item VÁLIDO = arquivo .md da área que NÃO é cópia idêntica de um molde do template, NÃO contém `<preencha`,
  tem a ESTRUTURA MÍNIMA da área (campos/seções obrigatórios do modelo da área, abaixo) e tem CONTEÚDO
  (ao menos 3 campos, células ou parágrafos com 3 ou mais caracteres alfanuméricos). Uma linha solta por área,
  ou `<preencha>` trocado por "x", NÃO conta.
- Lacuna explícita = registro de lacuna COM motivo (ou fonte que falta), ou "preencher após <evento>". Conta como
  TRATADA: o arquivo curto que só registra a lacuna não é "conteúdo insuficiente". `<lacuna>`, `<lacuna: …>` e
  `(lacuna)` soltos, sem motivo, NÃO contam (nem como lacuna, nem como conteúdo).
- Cada área mostra "lacunas: <n> de <m> campo(s)" e lista com "aviso:" os arquivos com lacuna válida. Se mais de 50%
  dos campos da área forem lacuna, a área fica [COBERTA COM LACUNAS]: não bloqueia, mas o resumo avisa e a frase
  "Todas as áreas cobertas" não aparece.
- Fachada ("x", "a definir", "tbd", "pendente", "sim/não", "lorem ipsum"...) não é conteúdo.
- Item PENDENTE = cópia de molde, `<preencha`, sem estrutura mínima ou sem conteúdo. Pendente conta como
  NÃO coberto e bloqueia a área: preencha, marque o que falta como `<lacuna: ...>`, apague o arquivo que
  não se aplica ou justifique em NA.md.
- Área COBERTA = pelo menos 1 item válido e nenhum pendente.
- Áreas validadas pelo gate técnico (Galts, skills, rotinas, fluxos, apps, dashboards): a cobertura também roda
  `scripts/gate_tecnico.py` na pasta de trabalho e reprova a área se o gate apontar problema nela.
- N/A justificado = `<pasta>/NA.md` com motivo, evidência e quem decidiu, sem `<preencha`.
- Aplicado ao próprio template, o resultado é sempre "FALTA" (tudo é molde): é o esperado.

Estrutura mínima por área (cada item é um campo `- **Campo:**` ou uma seção `## Seção`):
  empresa:     3 campos/seções preenchidos em qualquer arquivo da pasta
  processos:   Objetivo, Gatilho, um bloco ```mermaid
  galts:       Caso recorrente, Entradas e fontes, Responde a, insumos_origem
  skills:      Quando usar (gatilho), Passo a passo, Saída verificável
  rotinas:     Problema escrito, Galt responsável, 3. Passos classificados
  fluxos:      Etapas, Handoffs
  apps:        pasta apps/<id> com 01-briefing, 02-prd, 03-rfc e 04-adr-stack
  dashboards:  Métricas, Narrativa
"""
import hashlib
import pathlib
import re
import subprocess
import sys

AREAS = [("empresa", "Empresa"), ("processos", "Processos do cliente"), ("galts", "Galts"), ("skills", "Skills"),
         ("rotinas", "Rotinas"), ("fluxos", "Fluxos de trabalho"), ("apps", "Apps"), ("dashboards", "Dashboards")]
IGNORA = {"README.md", "_modelo.md", "formulario-modelo.md", "catalogo.md", "TEMPLATE-ROTINA.md",
          "DECISAO-LLM-OU-WORKFLOW.md"}
MARCA = "<preencha"
RAIZ_TEMPLATE = pathlib.Path(__file__).resolve().parent.parent
PASTAS_FORA_DO_MOLDE = {".git", "rascunho"}
MARCADOR_MOLDE = ".g4-molde"  # arquivo vazio na raiz do template; o repo do cliente não o tem (removido ao criar)


def _hash(p):
    return hashlib.sha256(p.read_bytes().strip()).hexdigest()


def hashes_do_molde(raiz_template=None):
    """Hash de todo .md do template (fora de .git e de rascunho/): é o que conta como 'molde'."""
    rt = pathlib.Path(raiz_template).resolve() if raiz_template else RAIZ_TEMPLATE
    return {_hash(f) for f in rt.rglob("*.md")
            if f.is_file() and not (set(f.relative_to(rt).parts) & PASTAS_FORA_DO_MOLDE)}


ESTRUTURA = {
    "processos": ["Objetivo", "Gatilho"],
    "galts": ["Caso recorrente", "Entradas e fontes", "Responde a", "insumos_origem"],
    "skills": ["Quando usar (gatilho)", "Passo a passo", "Saída verificável"],
    "rotinas": ["Problema escrito", "Galt responsável", "3. Passos classificados"],
    "fluxos": ["Etapas", "Handoffs"],
    "dashboards": ["Métricas", "Narrativa"],
}
AREAS_DO_GATE = {"galts", "skills", "rotinas", "fluxos", "apps", "dashboards"}
MIN_CONTEUDO = 3
MIN_CARACTERES = 3
SEPARADOR = re.compile(r"^\|?\s*:?-{3,}")


def _alfanum(s):
    return len(re.findall(r"\w", s))


def rotulos(texto):
    """Rótulos declarados: campos '- **Campo:**' e títulos '## Seção' (minúsculas)."""
    r = [m.strip().lower() for m in re.findall(r"^\s*[-*]\s+\*\*([^*]+?)\*\*", texto, re.M)]
    r += [m.strip().lower() for m in re.findall(r"^#{2,3}\s+(.+?)\s*$", texto, re.M)]
    return r


ENUMERACAO_MOLDE = re.compile(r"^[\wÀ-ú ]+( \| [\wÀ-ú ]+)+$")
MARCACAO_MOLDE = re.compile(r"<[^<>\n]*>|_[a-z][a-z0-9_]*_")


def _util(valor):
    """Tira marcações de molde (<...>, _slug_) e mede o que sobra.
    <lacuna: motivo> é lacuna explícita válida e conta como conteúdo; <lacuna> solto, sem motivo, não conta."""
    v = TAG_LACUNA.sub(lambda m: " lacuna explícita " if analisar_lacunas(m.group(0))[1] else " ", valor)
    if PAREN_LACUNA.search(v) and not analisar_lacunas(valor)[1]:
        v = PAREN_LACUNA.sub(" ", v)  # '(lacuna)' solto, sem motivo, não é conteúdo
    return _alfanum(MARCACAO_MOLDE.sub(" ", v))


def contar_conteudo(texto):
    """Conta campos, células de tabela e parágrafos com conteúdo de verdade (>= 4 alfanuméricos,
    sem contar marcações de molde como <nome> ou _slug_). Blocos de código (diagramas) não contam."""
    n = 0
    em_codigo = False
    for linha in texto.splitlines():
        s = linha.strip()
        if s.startswith("```"):
            em_codigo = not em_codigo
            continue
        if em_codigo or not s or s.startswith("#") or SEPARADOR.match(s):
            continue
        if s.startswith("|"):
            n += sum(1 for c in s.strip("|").split("|") if _util(c) >= MIN_CARACTERES)
            continue
        m = re.match(r"^\s*(?:\d+\.|[-*])?\s*\*\*[^*]+\*\*:?\s*(.*)$", s)
        valor = m.group(1) if m else s
        if _util(valor) >= MIN_CARACTERES:
            n += 1
    return n


PLACEHOLDER_CURTO = {
    "x", "xx", "xxx", "xxxx", "ok", "todo", "tbd", "tba", "na", "n a", "n d", "definir", "preencher", "a preencher",
    "preencher aqui", "a definir", "a confirmar", "a levantar", "pendente", "lorem ipsum", "lorem", "ipsum",
    "sim não", "sim nao", "sim ou não", "sim ou nao", "s n", "yes no", "placeholder",
    "inserir aqui", "escreva aqui", "sem informação", "sem informacao",
}


def _normalizar_fachada(v):
    """Minúsculas, sem marcação markdown, espaços preservados entre palavras, pontuação trocada por espaço.
    'a definir' continua 'a definir' (antes a normalização tirava o espaço e virava 'adefinir')."""
    v = re.sub(r"[`*_]", "", v).lower()
    v = re.sub(r"[^\w]+", " ", v)
    return re.sub(r"\s+", " ", v).strip()


def _trivial(v):
    """Valor que não é conteúdo (fachada): 'x', 'xx', '-', 'todo', 'tbd', 'a definir', 'pendente', 'sim/não',
    'lorem ipsum', '...'. Valor vazio ou só marcação de molde (<...>, _slug_) não é trivial aqui: marcação é
    tratada pela contagem de conteúdo. <lacuna> solto é fachada; <lacuna: motivo> não é."""
    v = v.strip()
    if not v:
        return False
    if MARCA_LACUNA.search(v) or PAREN_LACUNA.search(v):
        resto = PAREN_LACUNA.sub("", TAG_LACUNA.sub("", v)).strip(" .;:,-—")
        return not analisar_lacunas(v)[1] and not resto
    limpo = MARCACAO_MOLDE.sub(" ", v).strip()
    if not limpo or ENUMERACAO_MOLDE.match(limpo):
        return False
    if not re.search(r"\w", limpo):
        return True  # só pontuação ou travessão: "—", "-"
    norm = _normalizar_fachada(limpo)
    if norm in PLACEHOLDER_CURTO:
        return True
    return norm.startswith("lorem ipsum")


def campos_triviais(texto):
    """Rótulos de campos/seções cujo conteúdo é trivial. Olha o valor do campo '- **Campo:** v' e, para seções,
    as linhas logo abaixo do título até a próxima linha com conteúdo (ou o próximo título)."""
    ruins = []
    linhas = texto.splitlines()
    em_codigo = False
    frontmatter = False
    i = 0
    titulo = None
    # frontmatter YAML no topo (skills)
    if linhas and linhas[0].strip() == "---":
        for j in range(1, len(linhas)):
            if linhas[j].strip() == "---":
                i = j + 1
                break
    corpo = []
    for linha in linhas[i:]:
        s = linha.strip()
        if s.startswith("```"):
            em_codigo = not em_codigo
            continue
        if em_codigo or not s or SEPARADOR.match(s) or s.startswith("|") and set(s) <= set("|-: "):
            continue
        corpo.append(s)

    def conteudo_de_tabela_ou_lista(s):
        if s.startswith("|"):
            return [c.strip() for c in s.strip("|").split("|")]
        return [re.sub(r"^(?:\d+\.|[-*])\s+", "", s)]

    k = 0
    while k < len(corpo):
        s = corpo[k]
        if s.startswith("#"):
            titulo = s.lstrip("#").strip()
            # primeira linha de conteúdo depois do título
            j = k + 1
            if j < len(corpo) and not corpo[j].startswith("#"):
                vals = conteudo_de_tabela_ou_lista(corpo[j])
                if corpo[j].startswith("|") and j + 1 < len(corpo) and SEPARADOR.match(corpo[j + 1]):
                    j += 1
                    if j + 1 < len(corpo) and corpo[j + 1].startswith("|"):
                        vals = conteudo_de_tabela_ou_lista(corpo[j + 1])
                if vals and all(_trivial(v) for v in vals):
                    ruins.append(titulo)
            k += 1
            continue
        m = re.match(r"^(?:\d+\.|[-*])?\s*\*\*([^*]+?)\*\*:?\s*(.*)$", s)
        if m:
            nome, v = m.group(1).strip().rstrip(":"), m.group(2).strip()
            if v:
                if _trivial(v):
                    ruins.append(nome)
            else:
                j = k + 1
                if j < len(corpo) and not corpo[j].startswith("#"):
                    vals = conteudo_de_tabela_ou_lista(corpo[j])
                    if vals and all(_trivial(x) for x in vals):
                        ruins.append(nome)
        k += 1
    return list(dict.fromkeys(ruins))


def falta_estrutura(pasta, texto):
    """Lista o que falta da estrutura mínima da área neste arquivo (vazio = ok)."""
    faltas = []
    r = rotulos(texto)
    for req in ESTRUTURA.get(pasta, []):
        if not any(x.startswith(req.lower()) for x in r):
            faltas.append(f"falta '{req}'")
    if pasta == "processos" and "```mermaid" not in texto:
        faltas.append("falta o diagrama ```mermaid")
    return faltas


def problemas_do_gate(raiz):
    """Roda o gate técnico na pasta de trabalho e devolve os problemas por área."""
    gate = pathlib.Path(__file__).with_name("gate_tecnico.py")
    r = subprocess.run([sys.executable, str(gate), str(raiz)], capture_output=True, text=True)
    por_area = {a: [] for a in AREAS_DO_GATE}
    for linha in r.stdout.splitlines():
        if not linha.startswith("- "):
            continue
        msg = linha[2:]
        rel = msg.replace(str(raiz.resolve()) + "/", "").replace(str(raiz) + "/", "")
        if re.search(r"(^|/)_modelo/|(^|/)(_modelo|TEMPLATE-ROTINA|DECISAO-LLM-OU-WORKFLOW|formulario-modelo)\.md", rel):
            continue
        # README.md, catalogo.md e exemplos/: o gate só os aponta quando a pasta validada não é molde (R11)
        if (raiz / ".g4-molde").is_file() and re.search(r"(^|/)exemplos/|(^|/)(README|catalogo)\.md", rel):
            continue
        for a in AREAS_DO_GATE:
            if re.search(rf"(^|/){a}/", rel):
                por_area[a].append(msg)
                break
    return por_area


def classificar(raiz, pasta, molde):
    """Devolve (válidos, pendentes). Pendentes = lista de (caminho, motivo)."""
    p = raiz / pasta
    validos, pendentes = [], []
    if not p.is_dir():
        return validos, pendentes
    if pasta == "apps":
        return classificar_apps(raiz, p, molde)
    for f in sorted(p.rglob("*.md")):
        if f.name in IGNORA or f.name == "NA.md" or "exemplos" in f.relative_to(p).parts:
            continue
        texto = f.read_text(encoding="utf-8", errors="ignore")
        rel = f.relative_to(raiz)
        motivos = motivos_pendente(pasta, f, texto, molde)
        if motivos:
            pendentes.append((rel, "; ".join(motivos)))
        else:
            validos.append(rel)
    return validos, pendentes


MARCA_LACUNA = re.compile(r"<lacuna\b[^<>]*>", re.I)
TAG_LACUNA = MARCA_LACUNA
PAREN_LACUNA = re.compile(r"\(\s*lacuna\s*\)", re.I)
PREENCHER_APOS = re.compile(r"preencher\s+ap[oó]s\s+(?:[oa]s?\s+)?[\wÀ-ú]{3,}", re.I)
ROTULO_LACUNA = re.compile(
    r"^\s*(?:[-*]\s+|\d+\.\s+)?\*\*lacunas?\b[^*]*\*\*\s*:?\s*(.*)$|^\s*(?:[-*]\s+|\d+\.\s+)?\(?lacunas?\)?\s*:\s*(.*)$",
    re.I)
SEPARADOR_TABELA = re.compile(r"^\|?\s*:?-{3,}")
MOTIVO_VAZIO = {"", "motivo", "fonte", "a definir", "tbd", "todo", "x", "xx", "xxx", "pendente"}
LIMITE_LACUNAS = 0.5
PADRAO_DO_MOLDE = re.compile(r"\bPadr[aã]o:", re.I)  # texto padrão do molde ("Padrão: ...") não é motivo de lacuna


def _sem_marcacao(s):
    return re.sub(r"[`*_]", "", s)


def motivo_de_lacuna_valido(m):
    """Motivo aceitável: texto de verdade (pelo menos 2 palavras e 6 caracteres), não 'x', '…', 'motivo'."""
    m = _sem_marcacao(m).strip().strip(" .;:,-—…").lower()
    if m in MOTIVO_VAZIO:
        return False
    return len(re.findall(r"\w", m)) >= 6 and len(re.findall(r"[\wÀ-ú]+", m)) >= 2


PISTA_FALTA = re.compile(
    r"\b(sem fonte|sem rotina|sem linha de base|sem meta|n[aã]o h[aá]|n[aã]o lid[oa]|n[aã]o preenchid[oa]s?|"
    r"n[aã]o registrad[oa]s?|n[aã]o descrit[oa]s?|n[aã]o identificad[oa]s?|n[aã]o confirmad[oa]s?|"
    r"n[aã]o comprovad[oa]s?|n[aã]o obtid[oa]s?|n[aã]o indicad[oa]s?|n[aã]o definid[oa]s?|403|negad[oa]|"
    r"faltam?|ausente|indispon[ií]ve|nenhum[a]? fonte|nenhum documento)\b", re.I)


def _limpar_fragmento(s):
    s = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", s.strip())
    s = re.sub(r"^\s*\*\*[^*]+\*\*\s*:", "", s)  # só o rótulo '**Campo:**'; negrito de conteúdo fica
    return s.strip()


def analisar_lacunas(linha):
    """Classifica uma linha/célula quanto a lacunas.
    Devolve (tem_marcador, lacuna_valida, ocorrencias_validas).
    Lacuna válida:
      - '<lacuna: motivo>' com motivo (ou fonte que falta); '<lacuna>' e '<lacuna: …>' soltos NÃO contam;
      - 'Preencher após <evento>: ...';
      - '**Lacuna:** motivo' com motivo;
      - '(lacuna)' só se o fragmento em volta (entre separadores ':' ';' '|' ou fim de frase) diz o que falta
        (ex.: 'Conteúdo não lido por este repositório (lacuna)'). '(lacuna)' solto ou cercado de texto do molde
        ('Ajuste do cliente: (lacuna)') NÃO conta."""
    marcador = False
    validas = 0
    if PREENCHER_APOS.search(linha):
        marcador = True
        validas += 1
    for m in TAG_LACUNA.finditer(linha):
        marcador = True
        inner = m.group(0)[len("<lacuna"):-1].strip()
        if inner.startswith(":"):
            inner = inner[1:]
        if motivo_de_lacuna_valido(inner):
            validas += 1
    for m in ([] if PADRAO_DO_MOLDE.search(linha) else PAREN_LACUNA.finditer(linha)):
        marcador = True
        antes = re.split(r"[:;|]", linha[:m.start()])[-1]
        depois = re.split(r"[;|]", linha[m.end():])[0]
        frag = _limpar_fragmento(antes) + " " + depois.strip()
        frag = TAG_LACUNA.sub(" ", PAREN_LACUNA.sub(" ", frag))
        if motivo_de_lacuna_valido(frag) and PISTA_FALTA.search(frag):
            validas += 1
    r = ROTULO_LACUNA.match(linha)
    if r and not TAG_LACUNA.search(linha) and not PAREN_LACUNA.search(linha) and not PREENCHER_APOS.search(linha):
        resto = (r.group(1) or r.group(2) or "").strip()
        if resto:
            marcador = True
            if motivo_de_lacuna_valido(resto):
                validas += 1
    return marcador, validas > 0, validas


def lacuna_explicita(texto):
    """True se o arquivo tem ao menos uma lacuna válida (com motivo, ou 'preencher após <evento>')."""
    em_codigo = False
    secao_lacunas = False
    for linha in texto.splitlines():
        s = linha.strip()
        if s.startswith("```"):
            em_codigo = not em_codigo
            continue
        if em_codigo:
            continue
        if s.startswith("#"):
            secao_lacunas = bool(re.match(r"^#{1,6}\s*lacunas?\b", s, re.I))
            continue
        if analisar_lacunas(s)[1]:
            return True
        if secao_lacunas and s:
            corpo = re.sub(r"^(?:[-*]|\d+\.)\s+", "", s)
            marcador_solto = any(not motivo_de_lacuna_valido(m.group(0)[len("<lacuna"):-1].strip().lstrip(":"))
                                 for m in TAG_LACUNA.finditer(corpo))
            if (motivo_de_lacuna_valido(corpo) and not corpo.startswith("<") and not _trivial(corpo)
                    and not marcador_solto):
                return True
            secao_lacunas = False
    return False


def campos_do_texto(texto):
    """Campos de um arquivo: valor de cada campo '- **Campo:** v', cada célula de dados de tabela e cada
    parágrafo/item de lista. Títulos, separadores e blocos de código não contam."""
    campos = []
    em_codigo = False
    cabecalho_pendente = False
    linhas = texto.splitlines()
    inicio = 0
    if linhas and linhas[0].strip() == "---":
        for j in range(1, len(linhas)):
            if linhas[j].strip() == "---":
                inicio = j + 1
                break
    for linha in linhas[inicio:]:
        s = linha.strip()
        if s.startswith("```"):
            em_codigo = not em_codigo
            cabecalho_pendente = False
            continue
        if em_codigo:
            continue
        if not s or s.startswith("#"):
            cabecalho_pendente = False
            continue
        if s.startswith("|"):
            if SEPARADOR_TABELA.match(s):
                continue
            if not cabecalho_pendente:
                cabecalho_pendente = True  # primeira linha da tabela = cabeçalho
                continue
            campos += [c.strip() for c in s.strip("|").split("|")]
            continue
        cabecalho_pendente = False
        m = re.match(r"^(?:\d+\.|[-*])?\s*\*\*([^*]+?)\*\*:?\s*(.*)$", s)
        if m:
            if m.group(2).strip():
                campos.append(m.group(2).strip())
            continue
        campos.append(s)
    return campos


def contar_campos_e_lacunas(texto):
    """(total de campos preenchidos ou marcados como lacuna, campos que são lacuna válida).
    Campo vazio ou só '—' não entra no total."""
    total = validas = 0
    for c in campos_do_texto(texto):
        marcador, valida, _ = analisar_lacunas(c)
        if valida:
            total += 1
            validas += 1
        elif _util(c) > 0 or marcador:
            total += 1
    return total, validas


def arquivos_da_area(raiz, pasta):
    p = raiz / pasta
    if not p.is_dir():
        return []
    return [f for f in sorted(p.rglob("*.md"))
            if f.name not in IGNORA and f.name != "NA.md" and "exemplos" not in f.relative_to(p).parts]


def lacunas_da_area(raiz, pasta):
    """(total de campos, campos que são lacuna válida, arquivos com lacuna válida)."""
    total = validas = 0
    arquivos = []
    for f in arquivos_da_area(raiz, pasta):
        t, v = contar_campos_e_lacunas(f.read_text(encoding="utf-8", errors="ignore"))
        total += t
        validas += v
        if v:
            arquivos.append(f.relative_to(raiz))
    return total, validas, arquivos


def motivos_pendente(pasta, f, texto, molde):
    motivos = []
    if _hash(f) in molde:
        motivos.append("ainda é cópia do molde")
    if MARCA in texto:
        motivos.append(f"{texto.count(MARCA)} campo(s) com {MARCA}")
    motivos += falta_estrutura(pasta, texto)
    if not lacuna_explicita(texto):
        triv = campos_triviais(texto)
        if triv:
            motivos.append("campo(s) com valor curto ou de preenchimento: " + ", ".join(triv[:4]))
        if contar_conteudo(texto) < MIN_CONTEUDO:
            motivos.append(f"conteúdo insuficiente (menos de {MIN_CONTEUDO} campos/parágrafos preenchidos)")
    return motivos


def classificar_apps(raiz, p, molde):
    validos, pendentes = [], []
    for app in sorted(d for d in p.iterdir() if d.is_dir()):
        docs = list(app.glob("*.md"))
        rel = app.relative_to(raiz)
        motivos = []
        triv = []
        for d in docs:
            triv += campos_triviais(d.read_text(encoding="utf-8", errors="ignore"))
        if triv:
            motivos.append("seção/campo com valor curto demais para ser conteúdo: " + ", ".join(triv[:4]))
        for prefixo in ("01-briefing", "02-prd", "03-rfc", "04-adr-stack"):
            if not any(d.name.startswith(prefixo) for d in docs):
                motivos.append(f"falta {prefixo}*.md")
        textos = [d.read_text(encoding="utf-8", errors="ignore") for d in docs]
        if any(_hash(d) in molde for d in docs):
            motivos.append("tem arquivo que ainda é cópia do molde")
        n_pre = sum(x.count(MARCA) for x in textos)
        if n_pre:
            motivos.append(f"{n_pre} campo(s) com {MARCA}")
        if sum(contar_conteudo(x) for x in textos) < MIN_CONTEUDO:
            motivos.append("conteúdo insuficiente")
        if motivos:
            pendentes.append((rel, "; ".join(motivos)))
        else:
            validos.append(rel)
    return validos, pendentes


def na_valido(raiz, pasta, molde):
    na = raiz / pasta / "NA.md"
    if not na.is_file() or _hash(na) in molde:
        return False
    t = na.read_text(encoding="utf-8", errors="ignore")
    baixo = t.lower()
    return (bool(t.strip()) and MARCA not in t and "motivo" in baixo
            and ("evidência" in baixo or "evidencia" in baixo) and "decid" in baixo)


def main(args):
    molde_explicito = None
    forcar_cliente = False
    args = list(args)
    if "--molde" in args:
        i = args.index("--molde")
        if i + 1 >= len(args):
            print(__doc__)
            return 2
        molde_explicito = args[i + 1]
        del args[i:i + 2]
        if not pathlib.Path(molde_explicito).is_dir():
            print(f"Checkout do template não encontrado: {molde_explicito}")
            return 2
    if "--cliente" in args:
        forcar_cliente = True
        args.remove("--cliente")
    if len(args) != 1:
        print(__doc__)
        return 2
    raiz = pathlib.Path(args[0])
    if not raiz.is_dir():
        print(f"Pasta não encontrada: {raiz}")
        return 2
    repo_e_molde = (RAIZ_TEMPLATE / MARCADOR_MOLDE).is_file()
    if molde_explicito:
        molde = hashes_do_molde(molde_explicito)
        print(f"Modo: cliente; molde de referência = {molde_explicito}")
    elif repo_e_molde and not forcar_cliente:
        molde = hashes_do_molde()
        print("Modo: molde (o repositório do script tem o marcador .g4-molde; ele é a referência de cópia do molde)")
    else:
        molde = set()
        print("Modo: cliente; sem --molde: a comparação com o molde está desligada (as outras regras continuam)")
    gate = problemas_do_gate(raiz)
    faltam = []
    com_lacunas = []
    for pasta, nome in AREAS:
        validos, pendentes = classificar(raiz, pasta, molde)
        do_gate = gate.get(pasta, [])
        total, lacunas, arqs_lacuna = lacunas_da_area(raiz, pasta)
        resumo_lac = f"; lacunas: {lacunas} de {total} campo(s)"
        maioria = total > 0 and lacunas / total > LIMITE_LACUNAS
        if validos and not pendentes and not do_gate:
            if maioria:
                print(f"[COBERTA COM LACUNAS] {nome}: {len(validos)} arquivo(s) válido(s){resumo_lac}")
                com_lacunas.append(nome)
            else:
                print(f"[coberta] {nome}: {len(validos)} arquivo(s) válido(s){resumo_lac}")
            for rel in arqs_lacuna:
                print(f"    aviso: {rel} registra lacuna (com motivo ou 'preencher após <evento>')")
        elif not validos and not pendentes and not do_gate and na_valido(raiz, pasta, molde):
            print(f"[N/A justificado] {nome}")
        else:
            print(f"[FALTA] {nome}: {len(validos)} válido(s), {len(pendentes)} pendente(s){resumo_lac}")
            for rel, motivo in pendentes:
                print(f"    - {rel}: {motivo}")
            for msg in do_gate:
                print(f"    - gate técnico: {msg}")
            if not validos and not pendentes and not do_gate:
                print("    - nenhum item e sem NA.md válido (motivo, evidência e quem decidiu)")
            faltam.append(nome)
    if faltam:
        print("Não chegar ao checkpoint do repositório. Faltam: " + ", ".join(faltam))
        return 1
    if com_lacunas:
        print("AVISO: área(s) COBERTA(S) COM LACUNAS (mais de 50% dos campos são lacuna): " + ", ".join(com_lacunas)
              + ". Não bloqueia, mas as lacunas precisam ser fechadas ou aceitas explicitamente no checkpoint.")
        print("Áreas tratadas, com lacunas. Pode seguir para o checkpoint só com confirmação explícita do usuário.")
        return 0
    print("Todas as áreas cobertas. Pode seguir para o checkpoint (com confirmação explícita do usuário).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
