import os
from dotenv import load_dotenv

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
API_URL = "https://api.deepseek.com/v1/chat/completions"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

if not os.path.exists(DATA_DIR):
	os.makedirs(DATA_DIR)

ARQUIVO_DOS_ALUNOS = os.path.join(DATA_DIR, "alunos.json") 
ARQUIVO_DE_DESCRITORES = os.path.join(DATA_DIR, "descritores.json")
ARQUIVO_DE_QUESTOES = os.path.join(DATA_DIR, "banco_questoes.json")


