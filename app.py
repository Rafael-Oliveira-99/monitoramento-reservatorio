from colorama import Fore, Style

mensagens = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

# Função que retorna a cor conforme o nível
def cor_por_nivel(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE

# Exibe a situação do reservatório
def mostrar_situacao(nivel):
    if 1 <= nivel <= 5:
        cor = cor_por_nivel(nivel)
        print(cor + mensagens[nivel - 1] + Style.RESET_ALL)
    else:
        print(Fore.MAGENTA + "Nível inválido!" + Style.RESET_ALL)

# Exemplo de execução
for nivel in range(1, 6):
    mostrar_situacao(nivel)