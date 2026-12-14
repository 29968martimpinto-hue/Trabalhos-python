import pygame
import os
os.system("cls") # limpar ecrã do terminal

#inicializar os módulos da biblioteca pygame
pygame.init()

#dimensões da janela
largura = 800
altura = 600

ecra = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("O meu primeiro jogo")

#definir as cores no formato RGB (Red, Green, Blue)
fundo = (30, 30, 30)
azul = (0,100,255)
vermelho = (255, 0, 0)
verde = (0,255,00)
amarelo = (255,255,0)
branco = (255,255,255)

#lista de cores de quadrados
cores = [azul, amarelo, branco, verde]
indice_cor = 0

#posição inicial do quadrado
# O eixo x aumenta para a direita
# O eixo  Y aumenta para baixo
x = 100
y = 100

#dimensao e velocidade do quadrado
lado = 50
velocidade = 5

executar = True

#ciclo principal do jogo
while executar:
    #tratamento dos eventos
    for evento in pygame.event.get():
        
        #fechar janela
        if evento.type == pygame.QUIT:
            executar = False    

            
    # Limpar o ecrã e aplicar cor de fundo
    ecra.fill(fundo)

    #desenhar o quadrado móvel
    pygame.draw.rect(ecra, cores[indice_cor], (x, y, lado, lado))

                    #desenhar circulo vermelho
    pygame.draw.circle(ecra, vermelho[indice_cor], (400, 300),30 )

                    #Desenhar retangulo verde
    pygame.draw.rect(ecra, verde, (590, 450, 120, 50))

    #Atualizar a imagem apresentada no ecra
    pygame.display.flip()

            