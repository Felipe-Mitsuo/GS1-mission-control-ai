"""Interface CLI estilo Claude Code — usa Rich + prompt-toolkit."""

from datetime import datetime

import pyfiglet
from prompt_toolkit import PromptSession
from prompt_toolkit.styles import Style
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()
session = PromptSession(style=Style.from_dict({"prompt": "#06B6D4 bold"}))


def show_banner():
    """Exibe banner ASCII colorido no início."""
    banner = pyfiglet.figlet_format("MobilitySat", font="ansi_shadow")
    console.print(Text(banner, style="bold #06B6D4"))
    console.print(
        Panel.fit(
            "Sistema de monitoramento GNSS e análise por IA generativa.\n"
            "Trilha 4 — MobilitySat: navegação, mobilidade e logística.\n"
            "Use /help para ver os comandos · /exit para sair.\n"
            "Modelo: gpt-oss:120b via Ollama Cloud",
            title="◆ MISSION CONTROL AI",
            subtitle="connected",
            border_style="#06B6D4",
        )
    )


def show_response(text):
    """Renderiza resposta da IA em painel com timestamp."""
    now = datetime.now().strftime("%H:%M")
    console.print(Panel(str(text), title="◆ MobilitySat Control", subtitle=now, border_style="#06B6D4"))


def show_help():
    """Mostra tabela de comandos."""
    table = Table(title="Comandos disponíveis", border_style="#06B6D4")
    table.add_column("Comando", style="bold")
    table.add_column("Função")

    table.add_row("/help", "Mostra esta tabela de ajuda")
    table.add_row("/status", "Mostra um snapshot da telemetria atual")
    table.add_row("/about", "Explica a proposta do projeto")
    table.add_row("/cenarios", "Lista cenários de teste disponíveis")
    table.add_row("/cenario normal", "Força um cenário específico")
    table.add_row("/cenario reset", "Volta para telemetria aleatória")
    table.add_row("/clear", "Limpa a tela e mostra o banner novamente")
    table.add_row("/exit", "Encerra a aplicação")

    console.print(table)


def show_about():
    """Mostra informações do projeto."""
    console.print(
        Panel.fit(
            "MobilitySat simula um satélite GNSS de navegação.\n"
            "O sistema monitora drift do relógio atômico, sincronização com a constelação, "
            "integridade dos sinais L1/L5, precisão da efeméride, margem de potência, temperatura "
            "e link de telemetria.\n\n"
            "O objetivo é transformar telemetria técnica em decisões compreensíveis para engenharia, "
            "frotas logísticas e agricultura de precisão.",
            title="◆ Sobre o projeto",
            border_style="#06B6D4",
        )
    )


def run_cli(engine):
    """Loop principal da CLI."""
    show_banner()

    if engine.is_ready():
        console.print("✓ Engine status: IMPLEMENTADO\n", style="green")
    else:
        console.print("⚠ Engine status: AGUARDANDO IMPLEMENTAÇÃO ✗\n", style="yellow")

    while True:
        try:
            user_input = session.prompt("❯ ").strip()
        except (KeyboardInterrupt, EOFError):
            break

        if not user_input:
            continue

        if user_input == "/exit":
            break

        if user_input == "/help":
            show_help()
            continue

        if user_input == "/about":
            show_about()
            continue

        if user_input == "/status":
            show_response(engine.status_snapshot())
            continue

        if user_input == "/cenarios":
            show_response(engine.listar_cenarios())
            continue

        if user_input.startswith("/cenario"):
            partes = user_input.split(maxsplit=1)
            nome = partes[1].strip() if len(partes) > 1 else ""
            show_response(engine.definir_cenario(nome))
            continue

        if user_input == "/clear":
            console.clear()
            show_banner()
            continue

        resposta = engine.analyze(user_input)
        show_response(resposta)

    console.print("Encerrando Mission Control AI.", style="dim")