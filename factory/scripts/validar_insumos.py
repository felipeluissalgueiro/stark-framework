#!/usr/bin/env python3
"""Validador determinístico da saída da Factory (factory.insumos.v1). Só biblioteca padrão.

Uso: python3 factory/scripts/validar_insumos.py <insumos.json>
Sai com código 1 e lista os problemas se alguma invariante de CONTRATO-SAIDA.md falhar.
"""
import json
import re
import sys

ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,59}$")
TIPOS = {"venda", "onboarding", "aprofundamento", "process_ai", "formulario_processos", "entrevista"}
COBERTURA = {"completa no recorte", "parcial", "a validar"}


def validar(d):
    p = []
    if d.get("versao") != "factory.insumos.v1":
        p.append("versao deve ser factory.insumos.v1")
    for campo in ("cliente", "insumos", "empresa", "dores", "processos", "jev", "lacunas"):
        if campo not in d:
            p.append(f"campo obrigatório ausente: {campo}")
    if p:
        return p
    presentes = set()
    for i in d["insumos"]:
        if i.get("tipo") not in TIPOS:
            p.append(f"insumo com tipo inválido: {i.get('tipo')}")
        if i.get("situacao") == "presente":
            presentes.add(i.get("tipo"))
        elif i.get("situacao") in ("ausente", "sem_acesso"):
            if not any(i.get("tipo", "") in l for l in d["lacunas"]):
                p.append(f"insumo {i.get('tipo')} {i.get('situacao')} sem lacuna registrada que o cite")
    sistemas = set(d["empresa"].get("sistemas_cliente", []))
    vistos = set()
    ids_dores = set()

    def comum(item, rotulo):
        iid = item.get("id", "")
        if not ID.match(iid):
            p.append(f"{rotulo}: id inválido '{iid}'")
        if iid in vistos:
            p.append(f"{rotulo}: id repetido '{iid}'")
        vistos.add(iid)
        origem = item.get("insumos_origem") or []
        if not origem:
            p.append(f"{rotulo} {iid}: insumos_origem vazio")
        for o in origem:
            if o not in presentes:
                p.append(f"{rotulo} {iid}: insumos_origem cita '{o}', que não está presente")
        if not str(item.get("evidencia", "")).strip():
            p.append(f"{rotulo} {iid}: evidencia vazia")

    for dor in d["dores"]:
        comum(dor, "dor")
        ids_dores.add(dor.get("id"))
        if not isinstance(dor.get("hipotese"), bool):
            p.append(f"dor {dor.get('id')}: hipotese deve ser true/false")
    for proc in d["processos"]:
        comum(proc, "processo")
        if not proc.get("etapas"):
            p.append(f"processo {proc.get('id')}: sem etapas descritas (use lacunas)")
        if proc.get("cobertura") not in COBERTURA:
            p.append(f"processo {proc.get('id')}: cobertura inválida")
        for s in proc.get("sistemas", []):
            if s not in sistemas:
                p.append(f"processo {proc.get('id')}: sistema '{s}' fora de empresa.sistemas_cliente")
        for ref in proc.get("dores", []):
            if ref not in ids_dores:
                p.append(f"processo {proc.get('id')}: dor '{ref}' não existe")
    jev = d["jev"]
    if jev.get("situacao") not in ("usada", "indisponivel", "nao_aplicavel"):
        p.append("jev.situacao inválida")
    for r in jev.get("respostas", []):
        if r.get("valor") is not None and r.get("confianca", 0) < 0.6 and not r.get("trava_aplicada"):
            p.append(f"jev {r.get('id')}: confiança < 0,6 com valor escolhido e sem trava (T3)")
    if jev.get("situacao") == "usada" and jev.get("cobertura", 1) < 1:
        if not any("cobertura" in l.lower() for l in d["lacunas"]):
            p.append("jev.cobertura < 1 sem lacuna registrada (T5)")
    return p


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        dados = json.load(f)
    problemas = validar(dados)
    if problemas:
        print("REPROVADO:")
        for x in problemas:
            print(f"- {x}")
        return 1
    print(f"OK: {len(dados['dores'])} dores, {len(dados['processos'])} processos, jev={dados['jev']['situacao']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
