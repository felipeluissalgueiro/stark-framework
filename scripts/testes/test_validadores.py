#!/usr/bin/env python3
"""Testes dos validadores (Python puro, sem instalar nada).

Uso: python3 scripts/testes/test_validadores.py
Prova, entre outros, que:
- gate_tecnico.py aceita apps/<id> e REPROVA um PRD sem RNF-DS e sem RNF-SEG (antes dava OK falso);
- gate_tecnico.py não dá OK para pasta vazia e valida rotinas/;
- cobertura.py não conta molde nem <preencha> como coberto.
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[2]
GATE = RAIZ / "scripts" / "gate_tecnico.py"
COBERTURA = RAIZ / "scripts" / "cobertura.py"


def rodar(script, *args):
    r = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True)
    return r.returncode, r.stdout


PREENCHA = re.compile(r"<preencha[^>]*>")


def preencher(pasta):
    """Troca '<preencha...>' por conteúdo de cliente plausível (o cliente preenche os campos)."""
    for f in pathlib.Path(pasta).rglob("*.md"):
        f.write_text(PREENCHA.sub("Informação do cliente registrada com evidência do onboarding.", f.read_text(encoding="utf-8")), encoding="utf-8")


def copiar_app(destino, preenchido=True):
    """Copia o modelo de app para <destino>/apps/<id> e tira o '-modelo' dos nomes (como no cliente)."""
    app = pathlib.Path(destino) / "apps" / "meu-app"
    shutil.copytree(RAIZ / "templates/apps/app-builder", app)
    for f in app.glob("*-modelo.md"):
        f.rename(f.with_name(f.name.replace("-modelo", "")))
    if preenchido:
        preencher(app)
    return app


class GateApp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_app_valido_passa_com_caminho_apps_id(self):
        app = copiar_app(self.tmp)
        rc, saida = rodar(GATE, app)
        self.assertEqual(rc, 0, saida)

    def test_prd_sem_rnf_ds_e_sem_rnf_seg_reprova_com_caminho_apps_id(self):
        app = copiar_app(self.tmp)
        prd = next(app.glob("02-prd*.md"))
        texto = prd.read_text(encoding="utf-8")
        texto = re.sub(r"RNF-DS|RNF-SEG|@g4ai/ds", "REMOVIDO", texto)
        prd.write_text(texto, encoding="utf-8")
        rc, saida = rodar(GATE, app)
        self.assertEqual(rc, 1, saida)
        self.assertIn("RNF-DS", saida)
        self.assertIn("RNF-SEG", saida)

    def test_flag_app_equivale_ao_caminho(self):
        app = copiar_app(self.tmp)
        prd = next(app.glob("02-prd*.md"))
        prd.write_text(prd.read_text(encoding="utf-8").replace("RNF-SEG", "X"), encoding="utf-8")
        rc, saida = rodar(GATE, "--app", app)
        self.assertEqual(rc, 1, saida)
        self.assertIn("RNF-SEG", saida)

    def test_pasta_vazia_nao_da_ok_por_omissao(self):
        vazia = pathlib.Path(self.tmp) / "vazia"
        vazia.mkdir()
        rc, saida = rodar(GATE, vazia)
        self.assertEqual(rc, 1, saida)
        self.assertIn("nada para validar", saida)

    def test_pasta_inexistente_reprova(self):
        rc, _ = rodar(GATE, pathlib.Path(self.tmp) / "nao-existe")
        self.assertEqual(rc, 1)


class GateRotinas(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        (pathlib.Path(self.tmp) / "rotinas").mkdir()

    def test_rotina_no_padrao_novo_passa(self):
        modelo = RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md"
        shutil.copy(modelo, pathlib.Path(self.tmp) / "rotinas" / "pos-reuniao.md")
        preencher(pathlib.Path(self.tmp) / "rotinas")
        rc, saida = rodar(GATE, self.tmp)
        self.assertEqual(rc, 0, saida)

    def test_rotina_sem_fatos_e_fontes_reprova(self):
        texto = (RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md").read_text(encoding="utf-8")
        texto = texto.replace("## Fatos e fontes", "## Outra coisa")
        (pathlib.Path(self.tmp) / "rotinas" / "r.md").write_text(texto, encoding="utf-8")
        rc, saida = rodar(GATE, self.tmp)
        self.assertEqual(rc, 1, saida)
        self.assertIn("Fatos e fontes", saida)

    def test_rotina_sem_galt_responsavel_reprova(self):
        texto = (RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md").read_text(encoding="utf-8")
        texto = texto.replace("**Galt responsável:**", "**Quem:**")
        (pathlib.Path(self.tmp) / "rotinas" / "r.md").write_text(texto, encoding="utf-8")
        rc, saida = rodar(GATE, self.tmp)
        self.assertEqual(rc, 1, saida)
        self.assertIn("Galt responsável", saida)


class Cobertura(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_template_inteiro_nao_conta_como_coberto(self):
        rc, saida = rodar(COBERTURA, RAIZ)
        self.assertEqual(rc, 1, saida)
        self.assertNotIn("[coberta]", saida)

    def test_copia_do_molde_nao_conta(self):
        (self.tmp / "galts").mkdir()
        shutil.copy(RAIZ / "galts/coordenador.md", self.tmp / "galts/coordenador.md")
        rc, saida = rodar(COBERTURA, self.tmp)
        self.assertEqual(rc, 1)
        self.assertIn("[FALTA] Galts", saida)
        self.assertIn("cópia do molde", saida)

    def test_preencha_nao_conta(self):
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "perfil.md").write_text("# Perfil\nO que faz: <preencha: o que a empresa faz>\n", encoding="utf-8")
        rc, saida = rodar(COBERTURA, self.tmp)
        self.assertEqual(rc, 1)
        self.assertIn("[FALTA] Empresa", saida)
        self.assertIn("<preencha", saida)

    def test_arquivo_preenchido_conta_e_lacuna_explicita_e_aceita(self):
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "perfil.md").write_text(
            "# Perfil\n- **O que a empresa faz:** vende peças para oficinas.\n- **Clientes e canais:** oficinas, por telefone.\n"
            "- **Público:** <lacuna: a confirmar com o cliente>\n", encoding="utf-8")
        rc, saida = rodar(COBERTURA, self.tmp)
        self.assertIn("[coberta] Empresa", saida)

    def test_na_exige_motivo_evidencia_e_decisor(self):
        (self.tmp / "apps").mkdir()
        (self.tmp / "apps" / "NA.md").write_text("não precisa", encoding="utf-8")
        _, saida = rodar(COBERTURA, self.tmp)
        self.assertIn("[FALTA] Apps", saida)
        (self.tmp / "apps" / "NA.md").write_text("Motivo: sem quadro compartilhado. Evidência: onboarding. Decidido por: dono.", encoding="utf-8")
        _, saida = rodar(COBERTURA, self.tmp)
        self.assertIn("[N/A justificado] Apps", saida)


class NucleoSemFactory(unittest.TestCase):
    """O núcleo tem que funcionar sem a pasta factory/ (Factory é opcional e isolada)."""

    def test_validadores_do_nucleo_passam_sem_factory(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        copia = tmp / "repo"
        shutil.copytree(RAIZ, copia, ignore=shutil.ignore_patterns(".git", "factory", "rascunho", "__pycache__"))
        self.assertFalse((copia / "factory").exists())
        comandos = [
            [sys.executable, "scripts/checar_links.py", "."],
            [sys.executable, "scripts/validar_mermaid.py", "processos/", "templates/", "framework/"],
            [sys.executable, "scripts/gate_tecnico.py", "--modelos"],
            [sys.executable, "scripts/cobertura.py", "."],
        ]
        for cmd in comandos:
            r = subprocess.run(cmd, cwd=copia, capture_output=True, text=True)
            # cobertura.py aplicado ao template sempre dá 1 (tudo é molde): o que importa é rodar sem erro.
            esperado = {1} if cmd[1].endswith("cobertura.py") else {0}
            self.assertIn(r.returncode, esperado, f"{cmd[1]} falhou sem factory/:\n{r.stdout}{r.stderr}")
            self.assertNotIn("Traceback", r.stderr)

    def test_nucleo_nao_referencia_factory_por_link(self):
        """Links Markdown para factory/ só existem dentro de factory/ (no núcleo, só texto)."""
        ruins = []
        for md in RAIZ.rglob("*.md"):
            rel = md.relative_to(RAIZ)
            if rel.parts[0] in (".git", "factory", "rascunho"):
                continue
            for alvo in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
                if "factory/" in alvo or alvo.startswith("factory"):
                    ruins.append(f"{rel} -> {alvo}")
        self.assertEqual(ruins, [])




VARREDURA = RAIZ / "scripts" / "varredura.sh"


def git(repo, *args, env=None):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=env, check=True)


class Varredura(unittest.TestCase):
    """scripts/varredura.sh: flag --historico em qualquer posição e aviso de metadado de autor."""

    def repo_temporario(self, email_autor):
        repo = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, repo, True)
        git(repo, "init", "-q")
        (repo / "a.md").write_text("conteúdo comum\n", encoding="utf-8")
        git(repo, "add", ".")
        env = dict(__import__("os").environ)
        env.update({"GIT_AUTHOR_NAME": "teste", "GIT_AUTHOR_EMAIL": email_autor,
                    "GIT_COMMITTER_NAME": "teste", "GIT_COMMITTER_EMAIL": "bot" + "@" + "example.invalid"})
        git(repo, "commit", "-q", "-m", "inicial", env=env)
        return repo

    def rodar(self, *args, cwd=None):
        r = subprocess.run(["bash", str(VARREDURA), *args], capture_output=True, text=True, cwd=cwd)
        return r.returncode, r.stdout

    def test_flag_historico_nas_tres_posicoes(self):
        repo = self.repo_temporario("bot" + "@" + "example.invalid")
        saidas = []
        for args in (["--historico", str(repo)], [str(repo), "--historico"], ["--historico"]):
            rc, saida = self.rodar(*args, cwd=repo if args == ["--historico"] else None)
            self.assertEqual(rc, 0, saida)
            self.assertIn("histórico de todos os commits", saida, f"a flag foi ignorada em {args}")
            saidas.append(saida)
        self.assertEqual(saidas[0], saidas[1])

    def test_sem_flag_nao_varre_historico(self):
        repo = self.repo_temporario("bot" + "@" + "example.invalid")
        rc, saida = self.rodar(str(repo))
        self.assertEqual(rc, 0)
        self.assertNotIn("histórico de todos os commits", saida)

    def test_aviso_de_autor_pessoal_mascarado_e_linha_final(self):
        repo = self.repo_temporario("pessoa" + "@" + "gmail.com")
        rc, saida = self.rodar("--historico", str(repo))
        self.assertEqual(rc, 0, "aviso de autor não bloqueia")
        self.assertIn("e-mail pessoal", saida)
        self.assertNotIn("pessoa" + "@" + "gmail.com", saida, "o valor completo não pode aparecer")
        self.assertIn("pe***@", saida)
        self.assertIn("sem segredos; 1 aviso de autor", saida)  # só o autor; o committer é de example.invalid

    def test_sem_aviso_de_autor_diz_sem_achados(self):
        repo = self.repo_temporario("bot" + "@" + "example.invalid")
        rc, saida = self.rodar("--historico", str(repo))
        self.assertEqual(rc, 0)
        self.assertIn("sem avisos de autor", saida)
        self.assertTrue(saida.rstrip().endswith("sem achados"), saida)


class CoberturaConteudoGenerico(unittest.TestCase):
    AREAS = ["empresa", "processos", "galts", "skills", "rotinas", "fluxos", "apps", "dashboards"]

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_uma_linha_por_area_nao_conta(self):
        for a in self.AREAS:
            (self.tmp / a).mkdir()
            (self.tmp / a / "item.md").write_text("conteúdo genérico da área\n", encoding="utf-8")
        rc, saida = rodar(COBERTURA, self.tmp)
        self.assertEqual(rc, 1, saida)
        self.assertNotIn("[coberta]", saida)

    def _modelo_com_x(self, origem, destino):
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(PREENCHA.sub("x", origem.read_text(encoding="utf-8")), encoding="utf-8")

    def test_preencha_trocado_por_x_nao_conta(self):
        pares = [
            (RAIZ / "empresa/perfil.md", self.tmp / "empresa/perfil.md"),
            (RAIZ / "processos/_modelo.md", self.tmp / "processos/p.md"),
            (RAIZ / "galts/_modelo.md", self.tmp / "galts/g.md"),
            (RAIZ / "templates/skills/_modelo/SKILL.md", self.tmp / "skills/s/SKILL.md"),
            (RAIZ / "rotinas/construcao/TEMPLATE-ROTINA.md", self.tmp / "rotinas/r.md"),
            (RAIZ / "templates/fluxos/_modelo.md", self.tmp / "fluxos/f.md"),
            (RAIZ / "templates/dashboards/_modelo.md", self.tmp / "dashboards/d.md"),
        ]
        for origem, destino in pares:
            self._modelo_com_x(origem, destino)
        for f in (RAIZ / "templates/apps/app-builder").glob("*.md"):
            self._modelo_com_x(f, self.tmp / "apps/a" / f.name.replace("-modelo", ""))
        rc, saida = rodar(COBERTURA, self.tmp)
        self.assertEqual(rc, 1, saida)
        self.assertNotIn("[coberta]", saida)

    def test_cliente_preenchido_com_estrutura_conta(self):
        for a in self.AREAS:
            if (RAIZ / a).is_dir():
                shutil.copytree(RAIZ / a, self.tmp / a)
        shutil.copytree(RAIZ / "templates/skills/_modelo", self.tmp / "skills/s")
        (self.tmp / "fluxos").mkdir(exist_ok=True)
        shutil.copy(RAIZ / "templates/fluxos/_modelo.md", self.tmp / "fluxos/f.md")
        (self.tmp / "dashboards").mkdir(exist_ok=True)
        shutil.copy(RAIZ / "templates/dashboards/_modelo.md", self.tmp / "dashboards/d.md")
        shutil.copy(RAIZ / "processos/exemplos/proc-exemplo.md", self.tmp / "processos/proc-operacoes-01.md")
        shutil.copytree(RAIZ / "templates/apps/app-builder", self.tmp / "apps/a")
        for f in (self.tmp / "apps/a").glob("*-modelo.md"):
            f.rename(f.with_name(f.name.replace("-modelo", "")))
        preencher(self.tmp)
        proc = self.tmp / "processos/proc-operacoes-01.md"
        proc.write_text(proc.read_text(encoding="utf-8") + "\nNota do cliente: revisado no onboarding.\n", encoding="utf-8")
        rc, saida = rodar(COBERTURA, self.tmp)
        self.assertEqual(rc, 0, saida)


class GatePreenchaCliente(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_preencha_reprova_em_todas_as_areas_do_cliente(self):
        casos = {
            "rotinas/r.md": RAIZ / "rotinas/construcao/TEMPLATE-ROTINA.md",
            "fluxos/f.md": RAIZ / "templates/fluxos/_modelo.md",
            "dashboards/d.md": RAIZ / "templates/dashboards/_modelo.md",
            "skills/s/SKILL.md": RAIZ / "templates/skills/_modelo/SKILL.md",
        }
        for destino, origem in casos.items():
            alvo = self.tmp / destino
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(origem, alvo)
            rc, saida = rodar(GATE, self.tmp)
            self.assertEqual(rc, 1, f"{destino}: {saida}")
            self.assertIn("<preencha", saida, destino)
            alvo.unlink()

    def test_app_com_preencha_reprova_pelo_caminho_apps_id(self):
        app = copiar_app(self.tmp, preenchido=False)
        rc, saida = rodar(GATE, app)
        self.assertEqual(rc, 1, saida)
        self.assertIn("<preencha", saida)




class LacunaExplicitaEModo(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_arquivo_curto_que_registra_lacuna_com_motivo_conta(self):
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "cultura-e-tom.md").write_text(
            "# Cultura e tom\n**Lacuna:** nenhuma fonte registra o tom da empresa.\n", encoding="utf-8")
        _, saida = rodar(COBERTURA, self.tmp)
        self.assertIn("[coberta] Empresa", saida)

    def test_secao_lacunas_preenchida_com_x_nao_conta(self):
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "a.md").write_text("# A\n## Lacunas\n- x\n", encoding="utf-8")
        _, saida = rodar(COBERTURA, self.tmp)
        self.assertIn("[FALTA] Empresa", saida)

    def test_gate_ignora_template_rotina_com_preencha(self):
        (self.tmp / "rotinas" / "construcao").mkdir(parents=True)
        shutil.copy(RAIZ / "rotinas/construcao/TEMPLATE-ROTINA.md", self.tmp / "rotinas" / "construcao" / "TEMPLATE-ROTINA.md")
        modelo = RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md"
        shutil.copy(modelo, self.tmp / "rotinas" / "pos-reuniao.md")
        preencher(self.tmp / "rotinas")
        # devolve o <preencha> só ao molde
        shutil.copy(RAIZ / "rotinas/construcao/TEMPLATE-ROTINA.md", self.tmp / "rotinas" / "construcao" / "TEMPLATE-ROTINA.md")
        rc, saida = rodar(GATE, self.tmp)
        self.assertEqual(rc, 0, saida)

    def test_modo_cliente_desliga_comparacao_com_molde(self):
        (self.tmp / "empresa").mkdir()
        shutil.copy(RAIZ / "empresa/perfil.md", self.tmp / "empresa/perfil.md")
        _, saida = rodar(COBERTURA, "--cliente", self.tmp)
        self.assertIn("Modo: cliente", saida)
        self.assertNotIn("ainda é cópia do molde", saida)



class Rodada3RessalvasAmelia(unittest.TestCase):
    """Testes negativos de R7 a R11 (ressalvas da Amélia sobre d38b6ed)."""
    AREAS = ["empresa", "processos", "galts", "skills", "rotinas", "fluxos", "apps", "dashboards"]

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _molde_todo_trocado(self, destino, marca):
        for a in ["empresa", "processos", "galts", "rotinas"]:
            shutil.copytree(RAIZ / a, destino / a, dirs_exist_ok=True)
        (destino / "processos" / "p.md").write_text((RAIZ / "processos/_modelo.md").read_text(encoding="utf-8"), encoding="utf-8")
        shutil.copytree(RAIZ / "templates/skills/_modelo", destino / "skills/s")
        (destino / "fluxos").mkdir(exist_ok=True)
        shutil.copy(RAIZ / "templates/fluxos/_modelo.md", destino / "fluxos/f.md")
        (destino / "dashboards").mkdir(exist_ok=True)
        shutil.copy(RAIZ / "templates/dashboards/_modelo.md", destino / "dashboards/d.md")
        shutil.copytree(RAIZ / "templates/apps/app-builder", destino / "apps/a")
        for f in (destino / "apps/a").glob("*-modelo.md"):
            f.rename(f.with_name(f.name.replace("-modelo", "")))
        for f in destino.rglob("*.md"):
            f.write_text(PREENCHA.sub(marca, f.read_text(encoding="utf-8")), encoding="utf-8")

    # R7
    def test_r7_lacuna_solta_sem_motivo_nao_conta(self):
        (self.tmp / "empresa").mkdir()
        for texto in ["# A\n<lacuna>\n", "# A\n(lacuna)\n", "# A\n- **Tom:** <lacuna>\n- **Público:** (lacuna)\n- **Porte:** <lacuna>\n"]:
            (self.tmp / "empresa" / "a.md").write_text(texto, encoding="utf-8")
            _, saida = rodar(COBERTURA, "--cliente", self.tmp)
            self.assertIn("[FALTA] Empresa", saida, texto)
            self.assertIn("lacunas: 0 de", saida, texto)

    def test_r7_lacuna_com_motivo_ou_preencher_apos_conta_e_e_avisada(self):
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "visita.md").write_text(
            "# Visita\nVer roteiro. Preencher após a visita: o que mudou, decisões e próxima data.\n", encoding="utf-8")
        (self.tmp / "empresa" / "perfil.md").write_text(
            "# Perfil\n- **O que faz:** vende no atacado.\n- **Porte:** 40 pessoas.\n- **Região:** São Paulo.\n", encoding="utf-8")
        _, saida = rodar(COBERTURA, "--cliente", self.tmp)
        self.assertIn("[coberta] Empresa", saida)
        self.assertRegex(saida, r"Empresa: \d+ arquivo\(s\) válido\(s\); lacunas: 1 de \d+ campo\(s\)")
        self.assertIn("aviso: empresa/visita.md registra lacuna", saida)

    def test_r7_molde_inteiro_trocado_por_lacuna_com_motivo_nao_diz_todas_cobertas(self):
        self._molde_todo_trocado(self.tmp, "<lacuna: sem fonte>")
        _, saida = rodar(COBERTURA, "--cliente", self.tmp)
        self.assertNotIn("Todas as áreas cobertas", saida)
        self.assertIn("[COBERTA COM LACUNAS]", saida)
        self.assertIn("AVISO: área(s) COBERTA(S) COM LACUNAS", saida)

    def test_r7_molde_inteiro_trocado_por_lacuna_solta_reprova(self):
        for i, marca in enumerate(["<lacuna>", "<lacuna: …>", "(lacuna)"]):
            destino = self.tmp / f"caso{i}"
            destino.mkdir()
            self._molde_todo_trocado(destino, marca)
            rc, saida = rodar(COBERTURA, "--cliente", destino)
            self.assertEqual(rc, 1, f"{marca}: {saida}")
            self.assertNotIn("Todas as áreas cobertas", saida, marca)
            self.assertIn("[FALTA] Galts", saida, marca)
            self.assertIn("[FALTA] Empresa", saida, marca)
            self.assertNotIn("[COBERTA COM LACUNAS]", saida, marca)

    def test_r7_maioria_de_lacunas_vira_coberta_com_lacunas_sem_bloquear(self):
        self._molde_todo_trocado(self.tmp, "Informação do cliente registrada com evidência do onboarding.")
        shutil.rmtree(self.tmp / "empresa")
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "lac.md").write_text(
            "# Empresa\n- **Tom:** <lacuna: sem fonte>\n- **Alçadas:** <lacuna: sem fonte>\n"
            "- **Stack:** <lacuna: sem fonte>\n- **Time:** <lacuna: sem fonte>\n- **O que faz:** vende no atacado.\n",
            encoding="utf-8")
        rc, saida = rodar(COBERTURA, "--cliente", self.tmp)
        self.assertEqual(rc, 0, saida)
        self.assertIn("[COBERTA COM LACUNAS] Empresa", saida)
        self.assertNotIn("Todas as áreas cobertas", saida)

    # R8
    def test_r8_pasta_exemplos_acima_da_raiz_nao_esconde_preencha(self):
        base = self.tmp / "exemplos" / "cliente"
        (base / "skills" / "s").mkdir(parents=True)
        shutil.copy(RAIZ / "templates/skills/_modelo/SKILL.md", base / "skills/s/SKILL.md")
        rc, saida = rodar(GATE, base)
        self.assertEqual(rc, 1, saida)
        self.assertIn("<preencha", saida)

    # R9
    def test_r9_fachadas_com_espaco_reprovam(self):
        sys.path.insert(0, str(RAIZ / "scripts"))
        import cobertura
        for v in ["a definir", "A definir.", "tbd", "TBD", "sim/não", "sim/nao", "lorem ipsum",
                  "Lorem ipsum dolor sit amet", "pendente"]:
            self.assertTrue(cobertura._trivial(v), v)
        for v in ["TI", "São Paulo", "a definir depois da visita com o cliente"]:
            self.assertFalse(cobertura._trivial(v), v)
        (self.tmp / "empresa").mkdir()
        (self.tmp / "empresa" / "perfil.md").write_text(
            "# Perfil\n- **O que faz:** a definir\n- **Clientes:** tbd\n- **Porte:** pendente\n"
            "- **Região:** sim/não\n- **Tom:** lorem ipsum\n", encoding="utf-8")
        _, saida = rodar(COBERTURA, "--cliente", self.tmp)
        self.assertIn("[FALTA] Empresa", saida)

    # R10
    def _scripts_em(self, destino):
        (destino / "scripts").mkdir(parents=True, exist_ok=True)
        for nome in ["cobertura.py", "gate_tecnico.py"]:
            shutil.copy(RAIZ / "scripts" / nome, destino / "scripts" / nome)
        return destino / "scripts" / "cobertura.py"

    def test_r10_pasta_templates_sozinha_nao_define_molde(self):
        repo = self.tmp / "repo"
        (repo / "templates").mkdir(parents=True)
        script = self._scripts_em(repo)
        (repo / "empresa").mkdir()
        shutil.copy(RAIZ / "empresa/perfil.md", repo / "empresa/perfil.md")
        _, saida = rodar(script, repo)
        self.assertIn("Modo: cliente", saida)
        self.assertNotIn("Modo: molde", saida)
        (repo / ".g4-molde").write_text("", encoding="utf-8")
        _, saida = rodar(script, repo)
        self.assertIn("Modo: molde", saida)

    def test_r10_template_tem_marcador(self):
        self.assertTrue((RAIZ / ".g4-molde").is_file())

    # R11
    def test_r11_readme_catalogo_exemplos_do_cliente_com_preencha_reprovam(self):
        (self.tmp / "rotinas").mkdir()
        shutil.copy(RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md", self.tmp / "rotinas/r.md")
        preencher(self.tmp)
        for rel in ["rotinas/catalogo.md", "skills/README.md", "skills/exemplos/e.md"]:
            alvo = self.tmp / rel
            alvo.parent.mkdir(parents=True, exist_ok=True)
            alvo.write_text("# Título\n- <preencha>\n", encoding="utf-8")
            rc, saida = rodar(GATE, self.tmp)
            self.assertEqual(rc, 1, f"{rel}: {saida}")
            self.assertIn(rel, saida)
            alvo.unlink()

    def test_r11_no_molde_readme_catalogo_exemplos_sao_ignorados(self):
        molde = self.tmp / "molde"
        (molde / "rotinas" / "construcao" / "exemplos").mkdir(parents=True)
        shutil.copy(RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md", molde / "rotinas" / "r.md")
        preencher(molde)
        (molde / ".g4-molde").write_text("", encoding="utf-8")
        (molde / "rotinas" / "catalogo.md").write_text("# Catálogo\n<preencha>\n", encoding="utf-8")
        (molde / "rotinas" / "README.md").write_text("# README\n<preencha>\n", encoding="utf-8")
        shutil.copy(RAIZ / "rotinas/construcao/exemplos/pos-reuniao.md", molde / "rotinas" / "construcao" / "exemplos" / "e.md")
        rc, saida = rodar(GATE, molde)
        self.assertEqual(rc, 0, saida)

if __name__ == "__main__":
    unittest.main(verbosity=2)
