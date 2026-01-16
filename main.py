import sys
from config import *
from storage import Ger_Alunos, Ger_Descritores, Ger_Questoes
from engine import MotorIA
from interface import main_menu, c 
import logic 

def rodar():
    alunos = Ger_Alunos(ARQUIVO_DOS_ALUNOS)
    descs = Ger_Descritores(ARQUIVO_DE_DESCRITORES)
    quests = Ger_Questoes(ARQUIVO_DE_QUESTOES)
    ia = MotorIA()

    while True:
        opt = main_menu()

        if opt == "1":
            logic.menu_geracao(alunos, descs, quests, ia)

        elif opt == "2":
            logic.menu_alunos(alunos)

        elif opt == "3":
            logic.menu_descritores(descs)

        elif opt == "4":
            quests.visualizar_questoes()

        elif opt == "0":
            c.print("\n[bold red]Encerrando o programa... Até logo, mestre.[/bold red]")
            sys.exit()

if __name__ == "__main__":
    try:
        rodar()
    except KeyboardInterrupt:
        c.print("\n[red]Interrupção forçada. Saindo...[/red]")
        sys.exit()
