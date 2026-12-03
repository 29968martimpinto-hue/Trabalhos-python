import msvcrt # Permite ler uma tecla sem precisar pressionar Enter
import os
os.system("cls") # Limpar o ecrã

# Leitura e conversão dos dados
nome = input("Nome do aluno: ")
numero = int(input("Número do aluno: "))
idade_texto = input("Idade: ")
idade = int(idade_texto)
turma = input("Turma: ")
altura = float(input("Altura: (use ponto decimal) "))
peso = float(input("Peso: "))
inscrito = input("Aluno Inscrito (S/N): ") == "S"
classificacao = float(input("Classificação: "))

# Identificação dos tipos de dados
print("\n========== TIPOS DE DADOS ==========")

print(f"Nome: {type(nome)}")
print(f"Número: {type(numero)}")
print(f"Idade: {type(idade)}")
print(f"Turma: {type(turma)}")
print(f"Altura: {type(altura)}")
print(f"Peso: {type(peso)}")
print(f"Inscrito: {type(inscrito)}")
print(f"Classificação: {type(classificacao)}")   

print("\nPrima qualquer tecla para terminar...")
s = msvcrt.getch()

#Apresentação dos dados utilizando f-strings
print("\n==== FICHA DO ALUNO ====")

print(f"Nome: {nome}")
print(f"Número: {numero}")
print(f"Idade: {idade}")
print(f"Turma: {turma}")
print(f"Altura: {altura:.2f}m")
print(f"Peso: {peso:.1f} kg")
print(f"Aluno inscrito: {inscrito}")
print(f"Classificação: {classificacao:.2f} valores")

print("Concatenação de texto com conversão de dados")
print("o" + nome + "tem" + str(idade) + "anos.")

print("\nApresentação da mesma frase utilizando f-strings")

print("==========================")


print("\nPrima qualquer tecla para terminar...")
s = msvcrt.getch() #     