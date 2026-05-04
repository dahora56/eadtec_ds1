from colorama import Fore as cor
from random import randint as aleatorio

def VerificaNivel(nivel):
    match nivel:
        case 1:
            print(cor.RED, "Nível", nivel, ": Muito Baixo (CRÍTICO)")
        case 2:
            print(cor.YELLOW, "Nível", nivel, ": Baixo")
        case 3:
            print(cor.GREEN, "Nível", nivel, ": Médio")
        case 4:
            print(cor.CYAN, "Nível", nivel, ": Alto")
        case 5:
            print(cor.BLUE, "Nível", nivel, ": Muito Alto (ALERTA)")

VerificaNivel(aleatorio(1,5))

