# A biblioteca os permite executar comandos do sistema operativo.
import os 

#msvcrt permite detetar uma tecla pressionada na consola do Windows.
import msvcrt

# A biblioteca random permite geral escolhas aleatórias.
import random

# A lista guarda os nomes das jogadas pela ordem apresenta no menu.
opcoes = ["Pedra", "Papel", "Tesoura"]

# Contadores que registam o resultado de cada jogada.
vitorias = 0
derrotas = 0
empates = 0

# No Windows, o comando cls limpa o contéud da consola.
os.system("cls")
print("===== PEDRA, PAPEL E TESOURA =====")

# O Jogo continua enquanto nenhum dos participantes tiver 3 vitórias.
# Os empates não contam como vitórias nem como derrotas.
while vitorias < 3 and derrotas <3:
    print("\n1 - pedra")
    print("\n2 - Papel")
    print("\n3 - Tesoura")
    print("\n4 - Ver as Regras")
    # try permite tratar uma entrada que não possa ser convertida pa
   

    try:
        jogador = int(input("Escolhe uma opção: "))
        # As opções de 1 a 3 correspondem a jogadas válidas.
        if jogador >= 1 and jogador <= 3:
            # randint inclui os dois limites: pode escolher 1, 2 ou 
            computador = random.randint(1, 3)
            # Os índices da lista começam em 0, por isso subtraímos
            # As f-strings permitem inserir valores entre chavetas.
            print(f"\nJogador: {opcoes[jogador - 1]}")
            print(f"Computador: {opcoes[computador - 1]}")

            # Escolhas iguais resultam num empate.
            if jogador == computador:
                print("Empate!")
                empates += 1

            # O jogador ganha com pedra contra tesoura, papel contra pedra
            # Ou tesoura contra papel. O operador or aceita qualquer
            elif (jogador == 1 and computador == 3) or \
                (jogador == 2 and computador == 1) or \
                (jogador == 3 and computador == 2) or \
                print("Ganhaste esta jogada!"):
                vitorias += 1
 
            # Se não houve impate nem vitória de jogador
            else:
                print("O computador ganhou!")
                derrotas += 1

            print("\n----- Resultados -----")
            print(f"Vitórias: {vitorias}")
            print(f"Derrotas: {derrotas}")
            print(f"Empates: {empates}")

        # Consultar as regras não altera os contadores.
        elif jogador == 4:
            print("\n----- REGRAS DE JOGO -----")
            print("Pedra ganha à Tesoura")
            print("Tesoura ganha à Papel")
            print("Papel ganha à Pedra")
            print("Se as escolhas foram iguais, há empate.")
            print("Ganha ao primeiro a vencer 3 jogadas.")

        else:
            print("Escolhe uma opção entre 1 e 4!")

    # int() gera ValueError quando o texto introduzido não é um inteiro
    except ValueError:
        print("Erro! Deves introduzir um número inteiro.")

print("\n===== FIM DE JOGO =====")

# Ao sair do ciclo um dos participantes atingiu as 3 vitórias.
if vitorias == 3:
    print("Parabéns! Ganhaste o jogo")
else:
    print("O Computador ganhou o jogo")
# Aguarda uma tecla antes de fechar a consola.
print("\nPrime uma tecla para terminar...")
msvcrt.getch()