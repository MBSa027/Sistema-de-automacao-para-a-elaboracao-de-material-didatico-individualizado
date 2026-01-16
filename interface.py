from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt


c = Console()

def header():
    c.print(Panel.fit(
        " [bold green]Programa de desenvolvimento de exercicios personalizados[/bold green] ",
        subtitle="[dim]Controle Pedagógico[/dim]",
        border_style="green"
    ))

def main_menu():
    header()
    c.print("\n[bold cyan]>> OPÇÕES[/bold cyan]")
    c.print("  [1] Gerar Questões")
    c.print("  [2] Alunos & Turmas")
    c.print("  [3] Descritores")
    c.print("  [4] Banco de Dados (Histórico)")
    c.print("  [0] Sair")
    
    return Prompt.ask("\n[bold]Ação[/bold]", choices=["1", "2", "3", "4", "0"], default="1")

def ver_alunos(alunos):
    if not alunos:
        c.print("[red]Aviso: Lista vazia.[/red]")
        return

    t = Table(title="Lista de Estudantes", box=None)
    t.add_column("Nome", style="cyan")
    t.add_column("Turma", justify="center")
    t.add_column("Tags/Interesses", style="dim yellow")

    for a in alunos:
        tags = ", ".join(a.interesses) if a.interesses else "---"
        t.add_row(a.nome, a.turma, tags)

    c.print(t)
    c.print(f"[dim]Total: {len(alunos)} alunos cadastrados.[/dim]\n")
