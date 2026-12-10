#!/usr/bin/env python3
"""Testes do onboarding guiado (scripts/proximo_passo.py), Python puro.

Uso: python3 scripts/testes/test_proximo_passo.py
Prova que:
- no template sem estado, o primeiro passo é a abertura e a pergunta é a empresa;
- --iniciar cria o estado em rascunho/<empresa>/ (fora do Git) e o passo seguinte é o modo;
- lockstep: não dá para pular passo; o passo 1 exige --modo; o passo 2 exige insumos; área só fecha com cobertura;
- no repo do cliente com áreas já preenchidas, --iniciar faz a retomada e reabre a área que volta a reprovar;
- o roteiro tem os 13 passos (0 a 12), cada um com pergunta, critério de pronto e validador.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[2]


def copiar_repo(destino, molde=True):
    shutil.copytree(RAIZ, destino, ignore=shutil.ignore_patterns(".git", "__pycache__"), dirs_exist_ok=True)
    for d in (destino / "rascunho").iterdir():
        if d.is_dir():
            shutil.rmtree(d)
    if not molde:
        (destino / ".g4-molde").unlink()
    return destino


def rodar(raiz, *args):
    r = subprocess.run([sys.executable, str(raiz / "scripts" / "proximo_passo.py"), *args],
                       capture_output=True, text=True, cwd=raiz)
    return r.returncode, r.stdout + r.stderr


def preencher(pasta):
    for f in pathlib.Path(pasta).rglob("*.md"):
        t = re.sub(r"<preencha[^>]*>", "Informação da empresa registrada com evidência do onboarding.", f.read_text(encoding="utf-8"))
        f.write_text(t, encoding="utf-8")


class Roteiro(unittest.TestCase):
    def test_treze_passos_com_pergunta_pronto_e_validador(self):
        sys.path.insert(0, str(RAIZ / "scripts"))
        import proximo_passo
        passos = proximo_passo.ler_roteiro()
        self.assertEqual([p["n"] for p in passos], list(range(13)))
        for p in passos:
            self.assertTrue(p.get("Pergunta") or p.get("Pergunta (template)"), p["n"])
            self.assertTrue(p.get("Pronto quando"), p["n"])
            self.assertTrue(p.get("Validador"), p["n"])
        areas = [p["area"] for p in passos if p["area"]]
        self.assertEqual(areas, ["empresa", "processos", "galts", "skills", "rotinas", "fluxos", "apps", "dashboards"])


class Template(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.raiz = copiar_repo(self.tmp / "t")

    def test_sem_estado_pergunta_a_empresa(self):
        rc, out = rodar(self.raiz)
        self.assertEqual(rc, 0, out)
        self.assertIn("PRÓXIMO PASSO: 0", out)
        self.assertIn("qual é a empresa?", out)

    def test_iniciar_cria_estado_fora_do_git_e_segue_para_o_modo(self):
        rc, out = rodar(self.raiz, "--iniciar", "acme", "--por", "Pessoa")
        self.assertEqual(rc, 0, out)
        estado = json.loads((self.raiz / "rascunho/acme/onboarding/estado.json").read_text(encoding="utf-8"))
        self.assertEqual(estado["empresa"], "acme")
        self.assertEqual(estado["passo_atual"], 1)
        self.assertIn("PRÓXIMO PASSO: 1", out)

    def test_identificador_invalido_reprova(self):
        rc, _ = rodar(self.raiz, "--iniciar", "Empresa Com Espaço")
        self.assertEqual(rc, 2)

    def test_lockstep_e_gates(self):
        rodar(self.raiz, "--iniciar", "acme", "--por", "Pessoa")
        rc, out = rodar(self.raiz, "--concluir", "3", "--por", "Pessoa")
        self.assertEqual(rc, 1, out)
        self.assertIn("Lockstep", out)
        rc, _ = rodar(self.raiz, "--concluir", "1", "--por", "Pessoa")
        self.assertEqual(rc, 1)
        rc, _ = rodar(self.raiz, "--concluir", "1", "--modo", "guiado")
        self.assertEqual(rc, 2)
        rc, out = rodar(self.raiz, "--concluir", "1", "--modo", "guiado", "--por", "Pessoa")
        self.assertEqual(rc, 0, out)
        estado = json.loads((self.raiz / "rascunho/acme/onboarding/estado.json").read_text(encoding="utf-8"))
        self.assertEqual(estado["modo"], "guiado")
        self.assertEqual(estado["decisoes"][0]["quem"], "Pessoa")
        rc, out = rodar(self.raiz, "--concluir", "2", "--por", "Pessoa")
        self.assertEqual(rc, 1, out)
        (self.raiz / "rascunho/acme/insumos").mkdir()
        (self.raiz / "rascunho/acme/insumos/README.md").write_text("# Inventário\n- E1: entrevista\n", encoding="utf-8")
        rc, out = rodar(self.raiz, "--concluir", "2", "--por", "Pessoa")
        self.assertEqual(rc, 0, out)
        rc, out = rodar(self.raiz, "--concluir", "3", "--por", "Pessoa")
        self.assertEqual(rc, 1, out)
        self.assertIn("ainda não passa na cobertura", out)

    def test_json(self):
        rc, out = rodar(self.raiz, "--json")
        self.assertEqual(rc, 0, out)
        d = json.loads(out)
        self.assertEqual(d["passo"], 0)
        self.assertEqual(d["contexto"], "template")


class RepoDoCliente(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.raiz = copiar_repo(self.tmp / "c", molde=False)
        preencher(self.raiz / "empresa")
        (self.raiz / "insumos").mkdir()
        (self.raiz / "insumos/README.md").write_text("# Inventário\n- O1: onboarding\n", encoding="utf-8")

    def test_sem_estado_confirma_a_empresa(self):
        rc, out = rodar(self.raiz)
        self.assertEqual(rc, 0, out)
        self.assertIn("Contexto: repo do cliente", out)
        self.assertIn("confirma que vamos trabalhar", out)

    def test_retomada_e_reabertura(self):
        rc, out = rodar(self.raiz, "--iniciar", "cliente-x", "--por", "Pessoa")
        self.assertEqual(rc, 0, out)
        estado = json.loads((self.raiz / "onboarding/estado.json").read_text(encoding="utf-8"))
        self.assertEqual(estado["passos"]["2"]["situacao"], "retomada")
        self.assertEqual(estado["passos"]["3"]["situacao"], "retomada")
        self.assertEqual(estado["passo_atual"], 1)
        rodar(self.raiz, "--concluir", "1", "--modo", "guiado", "--por", "Pessoa")
        rc, out = rodar(self.raiz)
        self.assertIn("PRÓXIMO PASSO: 4", out)
        perfil = self.raiz / "empresa/perfil.md"
        perfil.write_text(perfil.read_text(encoding="utf-8") + "\n- **Campo novo:** <preencha>\n", encoding="utf-8")
        rc, out = rodar(self.raiz)
        self.assertIn("PRÓXIMO PASSO: 3", out)
        self.assertIn("reaberto", out)



import importlib.util
import json


def _modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


INV_ENTREVISTA = """# Inventário
| Código | Tipo | Situação | Fonte | Data |
|---|---|---|---|---|
| E1 | `entrevista` | presente | entrevista guiada com a responsável | 2026-12-09 |
"""


class TipoEntrevista(unittest.TestCase):
    """D-09 (Felipe, 09/12/2026): tipo de insumo `entrevista`."""

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.raiz = copiar_repo(self.tmp / "t")
        rodar(self.raiz, "--iniciar", "acme", "--por", "Pessoa")
        rodar(self.raiz, "--concluir", "1", "--modo", "guiado", "--por", "Pessoa")
        self.ins = self.raiz / "rascunho/acme/insumos"
        self.ins.mkdir(parents=True)

    def inventario(self, texto):
        (self.ins / "README.md").write_text(texto, encoding="utf-8")

    def entrevista(self, preencher=True):
        alvo = self.ins / "entrevista-2026-12-09.md"
        texto = (self.raiz / "onboarding/entrevista.modelo.md").read_text(encoding="utf-8")
        if preencher:
            texto = texto.replace("- **Quem respondeu (nome e papel):** <preencha>", "- **Quem respondeu (nome e papel):** Responsável pelo projeto")
            texto = texto.replace("- **Data e hora (com fuso):** <preencha: AAAA-MM-DD HH:MM BRT>", "- **Data e hora (com fuso):** 2026-12-09 09:30 BRT")
        alvo.write_text(texto, encoding="utf-8")

    def concluir2(self):
        return rodar(self.raiz, "--concluir", "2", "--por", "Pessoa")

    def test_tipo_consistente_no_schema_na_factory_e_no_onboarding(self):
        schema = json.loads((RAIZ / "factory/schemas/insumos.schema.json").read_text(encoding="utf-8"))
        do_schema = set(schema["$defs"]["tipo_insumo"]["enum"])
        factory = _modulo("validar_insumos", RAIZ / "factory/scripts/validar_insumos.py")
        onboarding = _modulo("proximo_passo", RAIZ / "scripts/proximo_passo.py")
        self.assertIn("entrevista", do_schema)
        self.assertEqual(do_schema, factory.TIPOS)
        self.assertEqual(do_schema, set(onboarding.TIPOS_INSUMO))
        for f in ("framework/INSUMOS.md", "factory/insumos/README.md", "factory/CONTRATO-SAIDA.md",
                  "galts/_modelo.md", "templates/skills/_modelo/SKILL.md", "docs/referencia/contratos.md"):
            self.assertIn("entrevista", (RAIZ / f).read_text(encoding="utf-8"), f)

    def test_factory_aceita_entrevista_como_origem(self):
        factory = _modulo("validar_insumos", RAIZ / "factory/scripts/validar_insumos.py")
        d = json.loads((RAIZ / "factory/exemplos/insumos-exemplo.json").read_text(encoding="utf-8"))
        d["insumos"] = [i for i in d["insumos"] if i["tipo"] not in ("onboarding", "formulario_processos")]
        d["insumos"].append({"tipo": "entrevista", "situacao": "presente",
                             "fonte": "Entrevista guiada (exemplo fictício)", "data": "2026-12-09"})
        d["dores"][0]["insumos_origem"] = ["entrevista"]
        d["processos"][0]["insumos_origem"] = ["entrevista"]
        self.assertEqual(factory.validar(d), [])
        d["insumos"][-1]["tipo"] = "entrevista_informal"
        self.assertTrue(any("tipo inválido" in p for p in factory.validar(d)))

    def test_entrevista_listada_sem_arquivo_reprova(self):
        self.inventario(INV_ENTREVISTA)
        rc, out = self.concluir2()
        self.assertEqual(rc, 1, out)
        self.assertIn("falta o arquivo insumos/entrevista-", out)

    def test_entrevista_com_molde_reprova_por_quem_e_data(self):
        self.inventario(INV_ENTREVISTA)
        self.entrevista(preencher=False)
        rc, out = self.concluir2()
        self.assertEqual(rc, 1, out)
        self.assertIn("Quem respondeu", out)
        self.assertIn("Data e hora", out)

    def test_entrevista_completa_fecha_o_passo_2(self):
        self.inventario(INV_ENTREVISTA)
        self.entrevista()
        rc, out = self.concluir2()
        self.assertEqual(rc, 0, out)
        self.assertIn("Passo 2 registrado", out)

    def test_arquivo_de_entrevista_sem_linha_no_inventario_reprova(self):
        self.entrevista()
        rc, out = self.concluir2()
        self.assertEqual(rc, 1, out)
        self.assertIn("não lista `entrevista` como presente", out)

    def test_tipo_invalido_no_inventario_reprova(self):
        self.inventario("# Inventário\n| Código | Tipo | Situação |\n|---|---|---|\n| X1 | `entrevistas` | presente |\n")
        rc, out = self.concluir2()
        self.assertEqual(rc, 1, out)
        self.assertIn("que não existe", out)

    def test_entrevista_ausente_no_inventario_nao_exige_arquivo(self):
        self.inventario("# Inventário\n| Código | Tipo | Situação |\n|---|---|---|\n"
                        "| O1 | `onboarding` | presente |\n| E1 | `entrevista` | ausente |\n")
        rc, out = self.concluir2()
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main(verbosity=1)
