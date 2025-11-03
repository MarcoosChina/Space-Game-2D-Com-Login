#***********************AVISOS***********************
# Retire o cursor da tela quando o jogo começar para evitar erros
# a opção 'score' no menu somente abre depois de jogar 1 vez
# A pontuação somente vai salvar no banco se após jogar o usuário entrar na opção 'score' do menu
# Os itens listados são alguns erros que surgiram e ainda estão presentes no projeto devido ao pouco tempo que foi disponibilizado para a realização do mesmo.

import pygame,sys
import os
from pygame.locals import *
from tkinter import *
from tkinter import messagebox
import random
from random import randint
from dotenv import load_dotenv
from sprites import Enemy, Nave, Bullets  # Atualizado para incluir Nave e Bullets
import settings
from database import conectar_bd, obter_jogadores, inserir_jogador, deletar_jogador, atualizar_pontuacao, inicializar_pontuacoes_nulas
import menu

global mp
mp = 0

# ... (imports permanecem no topo)

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()
pygame.display.set_caption("SA Project")

# Agora carregue as imagens e sons APÓS a inicialização
janela = pygame.display.set_mode((settings.JANELA_X, settings.JANELA_Y))
fundomenu = pygame.transform.scale(pygame.image.load(settings.FUNDO_MENU_IMG), (settings.JANELA_X, settings.JANELA_Y))
fundo = pygame.transform.scale(pygame.image.load(settings.FUNDO_BG_IMG), (settings.JANELA_X, settings.JANELA_Y))
gameover_img = pygame.transform.scale(pygame.image.load(settings.GAMEOVER_IMG), (settings.JANELA_X, settings.JANELA_Y))

music = pygame.mixer.Sound(settings.MUSIC_SND)
gameover_sound = pygame.mixer.Sound(settings.GAMEOVER_SND)
pygame.mixer.Sound.set_volume(music, 0.2)
pygame.mixer.Sound.set_volume(gameover_sound, 0.3)

font = pygame.font.Font(settings.FONT_PATH, 40)

clock = pygame.time.Clock()
click = False

global tempo_f
tempo_f = 0

pega_id = None
pont = 0

#===================
def draw_texto(text, font, color, surface, x, y):
    textobj = font.render(text, 1, color)
    textrect = textobj.get_rect()
    textrect.topleft = (x, y)
    surface.blit(textobj, textrect)
    
#===================

def main():
    menu = pygame.mixer.Sound(os.path.join('Assets', 'Sons', 'Menu.ogg'))
    pygame.mixer.Sound.set_volume(menu, 0.05)
    run = True
    while run:
        click = False
        pygame.mixer.Sound.play(menu, -1)
        pygame.display.update()
        clock.tick(120)
        
        # Mova os eventos para cá
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True
        
        janela.blit(fundomenu, (0,0))
        draw_texto('S.A Project', font, (settings.WHITE), janela, 350, 20)

        mx, my = pygame.mouse.get_pos()

        button_1 = pygame.Rect(400, 200, 105, 35)
        button_3 = pygame.Rect(400, 250, 105, 35)
        button_2 = pygame.Rect(400, 300, 105, 35)

        if button_1.collidepoint((mx, my)):
            if click:
                pygame.mixer.stop()
                pygame.mixer.Sound.play(music, -1)
                game()
        if button_2.collidepoint((mx, my)):
            if click:
                pygame.quit()
                sys.exit()
        if button_3.collidepoint((mx, my)):
            if click:
                score()

        pygame.draw.rect(janela, (settings.BLACK), button_1)
        pygame.draw.rect(janela, (settings.BLACK), button_2)
        draw_texto('Play', font, (settings.WHITE), janela, 400, 200)
        draw_texto('Score', font, (settings.WHITE), janela, 400, 250)
        draw_texto('Exit', font, (settings.WHITE), janela, 400, 300)

        # Remova o for event daqui
    pygame.quit()
#===================
def game():
    # definindo as cores
    green = (0, 255, 0)
    red = (255, 0, 0)
    texto = font.render("Score: ", True, (255, 255, 255), (0, 0, 0))
    pos_texto = texto.get_rect()
    pos_texto.center = (65, 50)
    timer = 0
    tempo_s = 0

    def draw_fundo():
        janela.blit(fundo, (0, 0))

    # Classes Nave e Bullets removidas - agora importadas de sprites.py

    #====================================================

    ADDENEMY = pygame.USEREVENT + 1
    pygame.time.set_timer(ADDENEMY, 1500)

    # criando grupo sprite
    nave_group = pygame.sprite.Group()
    bullet_group = pygame.sprite.Group()

    enemies = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group()

    # criando o player
    nave = Nave(int(settings.JANELA_X - 450), settings.JANELA_Y - 50, 3)
    nave_group.add(nave)

    janela_aberta = True
    while janela_aberta:
        # limtia o fps
        clock.tick(120)

        pygame.time.delay(50)
        draw_fundo()
        #mostrar_pontos(10, 10)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                janela_aberta = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    pygame.mixer.stop()
                    main()
                    janela_aberta = False
            elif event.type == ADDENEMY:
                new_enemy = Enemy()
                enemies.add(new_enemy)
                all_sprites.add(new_enemy)

        # updatando a nave
        nave.update()

        # Criar tiro se nave.shoot for True
        if nave.shoot:
            bullet = Bullets(nave.rect.centerx, nave.rect.top)
            bullet_group.add(bullet)
            nave.shoot = False

        # Desenhando a barra de vida
        pygame.draw.rect(janela, red, (nave.rect.x, (nave.rect.bottom + 10), 55, 7))
        if nave.life_remaining > 0:
            pygame.draw.rect(janela, green, (nave.rect.x, (nave.rect.bottom + 10), int(55 * (nave.life_remaining / nave.life_start)), 7))

        # updatando os sprites groups
        bullet_group.update()
        # aliens_group.update()
        enemies.update()

        # Verifica inimigos que saíram da tela
        for enemy in enemies:
            if enemy.rect.top > settings.JANELA_Y:  # Corrigido para JANELA_Y
                nave.life_remaining -= 1
                enemy.kill()
                if nave.life_remaining < 1:
                    tempo_f = tempo_s
                    nave.kill()
                    pygame.mixer.stop()
                    main()

        # Colisão da nave com inimigos
        if pygame.sprite.spritecollide(nave, enemies, True):
            nave.life_remaining -= 1
            if nave.life_remaining < 1:
                nave.kill()
                pygame.mixer.stop()
                main()

        # Colisão das balas com inimigos
        for bullet in bullet_group:
            if pygame.sprite.spritecollide(bullet, enemies, True):
                bullet.kill()

        for entity in all_sprites:
            janela.blit(entity.surf, entity.rect)

        # desenhando o sprite group
        nave_group.draw(janela)
        bullet_group.draw(janela)
        # aliens_group.draw(janela)

        janela.blit(texto, pos_texto)


        if (timer < 20):
            timer += 1
        else:
            tempo_s += 1
            texto = font.render("Score: " + str(tempo_s), True, (255, 255, 255))
            timer = 0

        global mp
        if tempo_s > mp:
            mp = tempo_s


        pygame.display.update()

    pygame.quit()
#===================

#salve somente quando clicar em 'score' no menu principal após a gameplay
def update_score():
    con = conectar_bd()
    global pont, pega_id

    if inicializar_pontuacoes_nulas(con):

        jogadores = obter_jogadores(con)

        id = menu.pega_id

        pontuacao = mp

        for i in jogadores:
            menu.pont = pont  # Atualiza a pontuação exibida com o valor do banco

            if i[0] == id:

                pont = int(i[-1])

        if pontuacao > pont:

            atualizar_pontuacao(con, id, pontuacao)

    con.close()
def score():
    run3 = True
    while run3:
        update_score()
        pygame.display.update()
        clock.tick(120)
        janela.blit(fundomenu, (0, 0))

        draw_texto('Maior Pontuacao', font, (settings.WHITE), janela, 350, 100)

        pontuacao = font.render('Pontos: ' + str(menu.pont), False, settings.WHITE)
        janela.blit(pontuacao, (300, 150))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    run3 = False

if __name__ == "__main__":
    
    load_dotenv()
    if menu.menu():
        main()  # Só chama main() se login for bem-sucedido



