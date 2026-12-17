import os
import random
import re
from datetime import date, datetime, timedelta, timezone

USER = os.environ.get("PROFILE_USER", "GSSantana129")
README = "README.md"
START = "<!-- ATIVIDADE:START -->"
END = "<!-- ATIVIDADE:END -->"
FENCE = "`" * 3

# contador de "dias sem derrubar produção": mude a data pra resetar 😅
DESDE = date(2026, 12, 17)

HUMORES = [
    "compilando ideias 🧠",
    "em modo debug 🐛",
    "sobrevivendo na base do café ☕",
    "hackeando (só em lab, claro) 🕶️",
    "pingando e esperando resposta 📡",
    "lendo log às 3 da manhã 🦉",
    "automatizando o que ia fazer à mão 🤖",
]

ERROS = [
    "Permission denied",
    "Connection timed out",
    "segmentation fault (core dumped)",
    "404: motivação não encontrada",
    "Works on my machine",
    "Host unreachable",
    "command not found: sono",
]

PIADAS = [
    "Não é bug, é feature não documentada.",
    "DNS: sempre é o DNS.",
    "A nuvem é só o computador de outra pessoa.",
    "Já tentou desligar e ligar de novo?",
    "sudo make me a sandwich",
    "chmod 777 resolve tudo. (Não resolve. Não faça isso.)",
    "git push --force: o botão vermelho do dev.",
    "Existem 10 tipos de pessoas: as que entendem binário e as que não.",
    "90% dos problemas de rede são cabo. Os outros 10% também.",
    "O firewall bloqueou tudo. Inclusive eu.",
    "Debugar é ser detetive num crime em que você é o culpado.",
    "Senha forte: admin123. Brincadeira, nunca use isso. 🔒",
]


def montar_bloco():
    fuso = timezone(timedelta(hours=-3))
    agora = datetime.now(fuso)
    hoje = agora.date()
    rnd = random.Random(hoje.toordinal())  # muda todo dia, igual o dia todo

    cafe = rnd.randint(2, 10)
    barra = "█" * cafe + "░" * (10 - cafe)
    dias = (hoje - DESDE).days

    linhas = [
        FENCE + "console",
        f"$ systemctl status {USER.lower()}",
        f"● {USER.lower()}.service - serviço de gambiarra em produção",
        "     Active: active (running)",
        f"      Humor: {rnd.choice(HUMORES)}",
        f"       Café: [{barra}] {cafe * 10}%",
        f" Último log: {rnd.choice(ERROS)}",
        f"Dias sem derrubar produção: {dias}",
        "",
        "$ fortune",
        f'"{rnd.choice(PIADAS)}"',
        FENCE,
        "",
        f"<sub>🤖 Atualizado automaticamente em {agora.strftime('%d/%m/%Y %H:%M')} (Brasília)</sub>",
    ]
    return "\n".join(linhas)


def main():
    with open(README, encoding="utf-8") as f:
        texto = f.read()

    if START not in texto or END not in texto:
        raise SystemExit("Marcadores ATIVIDADE nao encontrados no README.md")

    novo_bloco = f"{START}\n{montar_bloco()}\n{END}"
    padrao = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    novo_texto = padrao.sub(lambda _: novo_bloco, texto)

    if novo_texto != texto:
        with open(README, "w", encoding="utf-8") as f:
            f.write(novo_texto)
        print("README atualizado.")
    else:
        print("Nada mudou.")


if __name__ == "__main__":
    main()