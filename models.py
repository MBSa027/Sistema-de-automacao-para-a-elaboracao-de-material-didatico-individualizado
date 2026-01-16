import uuid

class Aluno:
	def __init__(self, nome, turma, id_aluno=None, interesses=None):
		self.id = id_aluno if id_aluno else str(uuid.uuid4())
		self.nome = nome
		self.turma = turma
		self.interesses = interesses if interesses is not None else []

	def to_dict(self):
		return {
			"id": self.id,
			"nome": self.nome,
			"turma": self.turma,
			"interesses": self.interesses
		}

	@staticmethod

	def from_dict(data):
		return Aluno(
			nome=data['nome'],
			turma=data.get('turma', 'sem turma'),
			id_aluno=data.get('id'),
			interesses=data.get('interesses', [])
		)


