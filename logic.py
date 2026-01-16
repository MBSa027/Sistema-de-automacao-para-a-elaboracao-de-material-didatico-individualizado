from rich.prompt import Prompt
from interface import c, ver_alunos
from models import Aluno


def menu_geracao(db_alunos, db_desc, db_quest, ia):
	c.print("\n[bold magenta]>> INICIAR JORNADA PEDAGÓGICA[/bold magenta]")

	if not db_alunos.alunos:
		c.print("[red]Erro: Nenhum aluno cadastrado![/red]")
		return

	ver_alunos(db_alunos.alunos)
	idx = Prompt.ask("\nEscolha o número do aluno", default="1")

	try:
		aluno = db_alunos.alunos[int(idx) - 1]
	except:
		c.print("[red]Seleção inválida.[/red]")
		return

	if not db_desc.dados:
		c.print("[yellow]Aviso: Nenhum descritor cadastrado.")
		return
	else:
		c.print("\n[cyan]Descritores disponiveis:[/cyan]")
		for cod, desc in db_desc.dados.items():
			c.print(f"- {cod}: {desc}")
		descritores_escolhidos = Prompt.ask("\nDigite os codigos dos descritores")

	c.print("\n[cyan]Nivel de Dificuldade:[/cyan]")
	c.print("1. [green]Fácil (Tutorial)[/green] | 2. [yellow]Médio (Aventura)[/yellow] | 3. [red]Difícil (Lendário)[/red]")
	dif_opt = Prompt.ask("Escolha o nível", choices=["1", "2", "3"], default="2")

	mapa_dif = {"1": "Fácil", "2": "Médio", "3": "Difícil"}
	dificuldade = mapa_dif[dif_opt]

	

	c.print(f"\n[cyan]Gerando desafio para:[/cyan] {aluno.nome}")
	tema = ", ".join(aluno.interesses) if aluno.interesses else ""

	c.print("[yellow]Programa está pensando... aguarde.[/yellow]")
	res = ia.gerar_rpg(aluno.nome, tema, descritores_escolhidos, dificuldade)

	c.print(f"\n[green]QUEST GERADA:[/green]\n{res}")

	db_quest.registrar(res, aluno.id)
	c.print("\n[dim]Quest salva no banco de dados.[/dim]")

def menu_alunos(db_alunos):
	while True:
		c.print("\n[bold cyan]-- GERENCIAR ALUNOS --[/bold cyan]")
		c.print("1. [green]+ Adicionar Novo[/green]")
		c.print("2. [white]Listar Todos[/white]")
		c.print("0. [dim]Voltar[/dim]")
        
		op = Prompt.ask("Ação", choices=["1", "2", "0"])

		if op == "1":
			nome = Prompt.ask("Nome do aluno")
			turma = Prompt.ask("Turma (ex: 9A, 8B)").upper()
			interesses = Prompt.ask("Interesses (separados por vírgula)").split(",")
            
			novo = Aluno(nome, turma, interesses=[i.strip() for i in interesses])
			db_alunos.adicionar(novo)
			c.print(f"[green]{nome} cadastrado com sucesso![/green]")
            
		elif op == "2":
			ver_alunos(db_alunos.alunos)
		else:
			break

def menu_descritores(db_desc):
	while True:
		c.print("\n[bold yellow]-- BANCO DE DESCRITORES --{/bold yellow]")
		c.print("1. [green]+ Novo Descritor[/green]")
		c.print("2. [white]Listar Todos[/white]")
		c.print("0. [dim]Voltar[/dim]")

		op = Prompt.ask("Acao", choices=["1", "2", "0"])

		if op == "1":
			cod = Prompt.ask("Codigo (descritor PAEBES ou Habilidade da BNCC)").upper()
			desc = Prompt.ask(f"Descricao para {cod}")
			db_desc.adicionar(cod, desc)
			c.print(f"[green]Descritor {cod} salvo![/green]")

		elif op == "2":
			if not db_desc.dados:
				c.print("[red]Vazio.[/red]")
			else:
				from rich.table import Table
				t = Table(title="Descritores Ativos")
				t.add_column("Cod", style="bold cyan")
				t.add_column("Descricao")
				for k, v in db_desc.dados.items():
					t.add_row(k, v)
				c.print(t)
		else:
			break

