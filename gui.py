import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame

from jogo_da_velha import criar_board, faz_movimento, \
    print_board, verifica_ganhador, verica_movimento

from minimax import movimento_ia
from ia_facil import movimentoIA_facil
from ia_medio import movimentoIA_medio

pygame.mixer.init()
pygame.mixer.music.load('musica.mp3')
pygame.mixer.music.play()

COR_TABELA = (241, 196, 15)
COR_MENU = (241, 196, 15)
COR_TEXTO = (0, 0, 0)

pygame.font.init()

def draw_board(win, board, dificuldade_texto):
    height = 600
    width = 600
    tamanho = 600 // 3
    COR_DA_GRADE = (0, 0, 0)

    for i in range(1, 3):
        pygame.draw.line(win, COR_DA_GRADE, (0, i * tamanho), (width, i * tamanho), 3)
        pygame.draw.line(win, COR_DA_GRADE, (i * tamanho, 0), (i * tamanho, height), 3)
        
    font = pygame.font.SysFont('comicsans', 100)
    for i in range(3):
        for j in range(3):
            if board[i][j] != ' ' and board[i][j] != '':
                text = font.render(str(board[i][j]), 1, COR_TEXTO)
                x = j * tamanho + 65 
                y = i * tamanho + 45
                win.blit(text, (x, y))

    font_hud = pygame.font.SysFont('comicsans', 20)
    texto_hud = font_hud.render(f"Dificuldade: {dificuldade_texto}", 1, COR_TEXTO)
    win.blit(texto_hud, (10, 10))

def redraw_window(win, board, dificuldade_texto):
    win.fill(COR_TABELA)
    draw_board(win, board, dificuldade_texto)

def draw_menu(win):
    win.fill(COR_MENU)
    font_titulo = pygame.font.SysFont('comicsans', 50)
    font_opcoes = pygame.font.SysFont('comicsans', 30)

    txt_titulo = font_titulo.render("Escolha a Dificuldade", 1, COR_TEXTO)
    txt_facio = font_opcoes.render("[1] - Fácil", 1, COR_TEXTO)
    txt_medio = font_opcoes.render("[2] - Médio", 1, COR_TEXTO)
    txt_dificil = font_opcoes.render("[3] - Difícil", 1, COR_TEXTO)

    win.blit(txt_titulo, (120, 150))
    win.blit(txt_facio, (230, 260))
    win.blit(txt_medio, (230, 310))
    win.blit(txt_dificil, (230, 360))
    pygame.display.update()

def draw_fim_jogo(win, mensagem):
    overlay = pygame.Surface((600, 600))
    overlay.set_alpha(220)
    overlay.fill(COR_MENU)
    win.blit(overlay, (0, 0))

    font_titulo = pygame.font.SysFont('comicsans', 50)
    font_opcoes = pygame.font.SysFont('comicsans', 30)

    txt_resultado = font_titulo.render(mensagem, 1, COR_TEXTO)
    txt_jogar_de_novo = font_opcoes.render("[R] - Escolher Nova Dificuldade", 1, COR_TEXTO)
    txt_sair = font_opcoes.render("[ESC] - Sair", 1, COR_TEXTO)

    win.blit(txt_resultado, (300 - txt_resultado.get_width() // 2, 180))
    win.blit(txt_jogar_de_novo, (300 - txt_jogar_de_novo.get_width() // 2, 290))
    win.blit(txt_sair, (300 - txt_sair.get_width() // 2, 350))
    pygame.display.update()

def menu_fim_jogo(win, clock, mensagem):
    while True:
        clock.tick(30)
        draw_fim_jogo(win, mensagem)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "sair"
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return "reiniciar"
                if event.key == pygame.K_ESCAPE:
                    return "sair"

def main():
    win = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Jogo da Velha")
    clock = pygame.time.Clock()

    while True:
        dificuldade = None
        dificuldade_texto = ""

        menu_ativo = True
        while menu_ativo:
            clock.tick(30)
            draw_menu(win)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1 or event.key == pygame.K_KP1:
                        dificuldade = "facil"
                        dificuldade_texto = "Fácil"
                        menu_ativo = False
                    elif event.key == pygame.K_2 or event.key == pygame.K_KP2:
                        dificuldade = "medio"
                        dificuldade_texto = "Médio"
                        menu_ativo = False
                    elif event.key == pygame.K_3 or event.key == pygame.K_KP3:
                        dificuldade = "dificil"
                        dificuldade_texto = "Difícil"
                        menu_ativo = False

        board = criar_board()
        jogador = 0

        jogo_rolando = True
        while jogo_rolando:
            clock.tick(30)
            ganhador = verifica_ganhador(board)
            
            redraw_window(win, board, dificuldade_texto)
            pygame.display.update()

            if ganhador != False:
                if ganhador == "EMPATE":
                    mensagem = "Deu Velha! (Empate)"
                elif ganhador == 'X' or ganhador == 0: 
                    mensagem = "Você Ganhou!"
                else:
                    mensagem = "A IA Ganhou!"

                escolha = menu_fim_jogo(win, clock, mensagem)

                if escolha == "reiniciar":
                    jogo_rolando = False
                else:
                    return

            if not jogo_rolando:
                break

            if jogador == 1:
                print_board(board)
                
                if dificuldade == "facil":
                    i, j = movimentoIA_facil(board)
                elif dificuldade == "medio":
                    i, j = movimentoIA_medio(board, jogador)
                else:
                    i, j = movimento_ia(board, jogador)

                if verica_movimento(board, i, j):
                    faz_movimento(board, i, j, jogador)
                    jogador = 0
                continue

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                
                elif event.type == pygame.MOUSEBUTTONUP:
                    pos = pygame.mouse.get_pos()
                    i = int(pos[1] / 200)
                    j = int(pos[0] / 200)

                    if verica_movimento(board, i, j):
                        faz_movimento(board, i, j, jogador)
                        print_board(board)
                        jogador = 1

main()