#!/usr/bin/env bash
# Varredura de segredos e dados pessoais.
# Uso: scripts/varredura.sh [--historico] [pasta]   (a flag pode vir antes ou depois da pasta)
#   --historico  também varre todas as versões de todos os commits (git log -p --all)
#                e confere os metadados de autor dos commits (aviso de e-mail pessoal).
# Os próprios arquivos de padrões (varredura.sh e gate_tecnico.py) ficam fora.
# Mostra só arquivo e linha (ou commit e arquivo) e o TIPO do achado, nunca o valor.
# Metadados de autor: só AVISO (não muda o código de saída) e o e-mail aparece mascarado.
set -u
HIST=0
ROOT=""
for a in "$@"; do
  case "$a" in
    --historico) HIST=1 ;;
    -*) echo "opção desconhecida: $a (uso: scripts/varredura.sh [--historico] [pasta])" >&2; exit 2 ;;
    *) if [ -n "$ROOT" ]; then echo "mais de uma pasta informada" >&2; exit 2; fi; ROOT="$a" ;;
  esac
done
ROOT="${ROOT:-.}"
PAT_SEGREDO='(ghp_|gho_|ghs_|github_pat_|sk-[A-Za-z0-9]{16,}|sk-ant-|xox[bpae]-|AKIA[0-9A-Z]{12,}|AIza[0-9A-Za-z_-]{30,}|g4k_[A-Za-z0-9]{8,}|g4t_[A-Za-z0-9]{8,}|Bearer [A-Za-z0-9._-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY|postgres(ql)?://[^ ]*:[^ ]*@|[a-z]+://[^ /:]+:[^ /@]+@)'
PAT_PESSOAL='([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|\+?55 ?\(?[0-9]{2}\)? ?9?[0-9]{4}-?[0-9]{4}|[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}|[0-9]{2}\.[0-9]{3}\.[0-9]{3}/[0-9]{4}-[0-9]{2}|@g\.us|[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3})'
rc=0
mostrar() { # arquivo:linha:conteudo -> arquivo:linha (tipo)
  cut -d: -f1,2 | sed "s/\$/ ($1)/"
}
echo "== segredos (árvore) =="
out=$(grep -rInE --exclude-dir=.git --exclude=varredura.sh --exclude=gate_tecnico.py "$PAT_SEGREDO" "$ROOT" | mostrar "possível segredo")
if [ -n "$out" ]; then echo "$out"; rc=1; fi
echo "== dados pessoais (árvore: e-mail, telefone, CPF, CNPJ, id de grupo, IP) =="
out=$(grep -rInE --exclude-dir=.git --exclude=varredura.sh --exclude=gate_tecnico.py "$PAT_PESSOAL" "$ROOT" | mostrar "possível dado pessoal")
if [ -n "$out" ]; then echo "$out"; rc=1; fi
if [ $HIST -eq 1 ]; then
  echo "== segredos e dados pessoais (histórico de todos os commits) =="
  if git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1; then
    out=$(git -C "$ROOT" log --all -p --no-color --format='commit %h' -- . ':(exclude)scripts/varredura.sh' ':(exclude)scripts/gate_tecnico.py' | awk -v ps="$PAT_SEGREDO" -v pp="$PAT_PESSOAL" '
      /^commit /{c=$2} /^\+\+\+ b\//{f=substr($0,7)}
      /^\+[^+]/{ if ($0 ~ ps) print c" "f" (possível segredo)"; else if ($0 ~ pp) print c" "f" (possível dado pessoal)" }' | sort -u)
    if [ -n "$out" ]; then echo "$out"; rc=1; fi
  else
    echo "aviso: $ROOT não é repositório Git; histórico não varrido"; rc=1
  fi
fi
if [ $HIST -eq 1 ] && git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1; then
  echo "== metadados de autor e committer (aviso; e-mail mascarado) =="
  avisos=$(git -C "$ROOT" log --all --format='%h %ae %ce' | awk '
    function mascara(e,   p, u, d) { p = index(e, "@"); if (p == 0) return "***"; u = substr(e, 1, p - 1); d = substr(e, p + 1); return substr(u, 1, 2) "***@" d }
    {
      for (i = 2; i <= 3; i++) {
        e = tolower($i)
        if (e ~ /@(gmail|googlemail|hotmail|outlook|live|msn|yahoo|ymail|icloud|me|mac|proton|protonmail|pm|aol|uol|bol|terra|ig|globo|zoho|gmx|yandex)\.[a-z.]+$/)
          print $1 " " (i == 2 ? "autor" : "committer") ": e-mail pessoal " mascara(e)
        else if (e ~ /@users\.noreply\.github\.com$/)
          print $1 " " (i == 2 ? "autor" : "committer") ": noreply do GitHub com usuário (e ID) " mascara(e)
      }
    }' | sort -u)
  if [ -n "$avisos" ]; then
    echo "$avisos"
    echo "AVISO: metadado de autor identifica pessoa. Não bloqueia; decidir antes de publicar o repo (ex.: e-mail noreply do GitHub nos próximos commits)."
  else
    echo "sem avisos de autor"
  fi
fi
N_AVISOS=0
if [ -n "${avisos:-}" ]; then N_AVISOS=$(printf '%s\n' "$avisos" | grep -c .); fi
if [ $rc -ne 0 ]; then
  echo "ACHADOS: revisar antes do push"
elif [ "$N_AVISOS" -gt 0 ]; then
  if [ "$N_AVISOS" -eq 1 ]; then echo "sem segredos; 1 aviso de autor"; else echo "sem segredos; $N_AVISOS avisos de autor"; fi
else
  echo "sem achados"
fi
exit $rc
