import json
import os 
from models import Aluno
from datetime import datetime
from rich.console import Console
from rich.panel import Panel


class Ger_Alunos:
	def __init__(self, filepath):
		self.filepath = filepath
		self.alunos = self.carregar()

	def carregar(self):
		if not os.path.exists(self.filepath):
			return[]

		try:
			with open(self.filepath, 'r', encoding = 'utf-8') as f:
				dados = json.load(f)
				return [Aluno.from_dict(item) for item in dados]
		except (json.JSONDecodeError, Exception):
			return []

	def salvar(self):
		with open(self.filepath, 'w', encoding = "utf-8") as f:
			lista_salvar = [aluno.to_dict() for aluno in self.alunos]
			json.dump(lista_salvar, f, indent=4, ensure_ascii=False)

	def adicionar(self, aluno):
		self.alunos.append(aluno)
		self.salvar()


class Ger_Descritores:
	def __init__(self, filepath):
		self.filepath = filepath
		self.dados = self.carregar()

	def carregar(self):
		if not os.path.exists(self.filepath):
			return{}
		try:
			with open(self.filepath, 'r', encoding="utf-8") as f:
				return json.load(f)
		except:
			return{}

	def salvar(self):
		with open(self.filepath, 'w', encoding="utf-8") as f:
			json.dump(self.dados, f, indent=4, ensure_ascii=False)

	def adicionar(self, codigo, descricao):
		self.dados[codigo] = descricao
		self.salvar()

class Ger_Questoes:
	def __init__(self, filepath):
		self.filepath = filepath
		self.historico = self.carregar()

	def carregar(self):
		if not os.path.exists(self.filepath):
			return []
		try:
			with open(self.filepath, 'r', encoding="utf-8") as f:
				return json.load(f)
		except:
			return []

	def registrar(self, texto, aluno_id):
		nova_q = {
			"aluno_id": aluno_id,
			"texto": texto,
			"data": datetime.now().strftime("%d/%m%Y %H:%M")
		}
		self.historico.append(nova_q)
		with open(self.filepath, 'w', encoding="utf-8") as f:
			json.dump(self.historico, f, indent=4, ensure_ascii=False)


	def visualizar_questoes(self):
		con = Console()

		if not self.historico:
			con.print("[yellow] Nenhuma questao no historico. [/yellow]")
			return

		for q in self.historico:
			con.print(Panel(q['texto'], title=f"Questao - {q['data']}", border_style="dim"))
