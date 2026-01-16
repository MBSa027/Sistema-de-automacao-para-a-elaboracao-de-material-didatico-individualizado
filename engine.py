import requests
import json
from config import DEEPSEEK_API_KEY, API_URL

class MotorIA:
    def __init__(self):
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
        }

    def _chamar_api(self, system_prompt, user_prompt, temperature=0.7):
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": temperature
        }
        try:
            res = requests.post(API_URL, headers=self.headers, json=payload, timeout=90)
            res.raise_for_status()
            return res.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Erro: {e}"

    def gerar_rpg(self, aluno_nome, interesses, descritores, dificuldade):
        # Prompt focado em narrativa e complexidade matemática.
        sys = "Você é um mestre de RPG e professor de matemática especialista em metodologias ativas."
        
        user = (
            f"Crie uma 'quest' de matemática para o aluno Protagonista: {aluno_nome}.\n"
            f"Universo Narrativo: {interesses}.\n"
            f"Nível de Dificuldade: {dificuldade}.\n"
            f"Tópicos Obrigatórios (Descritores): {descritores}.\n\n"
            "REGRAS:\n"
            "1. A matemática deve ser a ferramenta para resolver um conflito na história.\n"
            "2. Exija que o aluno tome uma decisão baseada nos cálculos.\n"
            "3. O tom deve ser épico e incentivador."
        )
        return self._chamar_api(sys, user, temperature=0.9)

    def avaliar_qualidade(self, exercicio_gerado):
        # Prompt para revisar o que o primeiro fez.
        sys = "Você é um revisor pedagógico rigoroso."
        user = f"Analise se este exercício está claro e se a matemática está correta:\n\n{exercicio_gerado}"
        return self._chamar_api(sys, user, temperature=0.3)
