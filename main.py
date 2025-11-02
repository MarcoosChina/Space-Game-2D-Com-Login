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
from sprites import Enemy
import settings
from database import conectar_bd, obter_jogadores, inserir_jogador, deletar_jogador, atualizar_pontuacao, inicializar_pontuacoes_nulas
from menu import menu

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
        pygame.mixer.Sound.play(menu, -1)
        pygame.display.update()
        clock.tick(120)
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

        click = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    click = True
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

    # classe da nave
    class Nave(pygame.sprite.Sprite):
        def __init__(self, x, y, life):
            pygame.sprite.Sprite.__init__(self)
            self.image = pygame.transform.scale(pygame.image.load(os.path.join('Assets', 'Imagens', 'Ship.png')), (55, 55))
            self.rect = self.image.get_rect()
            self.rect.center = [x, y]
            self.life_start = life
            self.life_remaining = life
            self.last_shot = pygame.time.get_ticks()

        def update(self):
            vel = 30
            # definindo o cooldown dos tiros (CD)
            CD = 700  # millisegundos

            # Movimentação da nave e suas limitações de espaço.
            key = pygame.key.get_pressed()
            if key[pygame.K_LEFT] and self.rect.x > 10:
                self.rect.x -= vel
            if key[pygame.K_RIGHT] and self.rect.x <= 840:
                self.rect.x += vel
            if key[pygame.K_UP] and self.rect.y >= 400:
                self.rect.y -= vel
            if key[pygame.K_DOWN] and self.rect.y <= 540:
                self.rect.y += vel
            # pausar e despausar a música
            if key[pygame.K_m]:
                pygame.mixer.pause()
            if key[pygame.K_n]:
                pygame.mixer.unpause()

            # Funcionará para limitar o "Fire rate" dos tiros
            time_now = pygame.time.get_ticks()

            # tiro
            if key[pygame.K_SPACE] and time_now - self.last_shot > CD:
                bullet = Bullets(self.rect.centerx, self.rect.top)
                bullet_group.add(bullet)
                self.last_shot = time_now

            # desenhando a barrinha de vida
            pygame.draw.rect(janela, settings.red, (self.rect.x, (self.rect.bottom + 10), 55, 7))
            if self.life_remaining > 0:
                pygame.draw.rect(janela, green, (
                    self.rect.x, (self.rect.bottom + 10), int(55 * (self.life_remaining / self.life_start)), 7))

            # sistema de colisão para perder vida
            if pygame.sprite.spritecollide(nave, enemies, True):
                self.life_remaining -= 1
                if self.life_remaining < 1:
                    nave.kill()
                    pygame.mixer.stop()
                    main()

    # classe do tiro da nave
    class Bullets(pygame.sprite.Sprite):
        def __init__(self, x, y):
            pygame.sprite.Sprite.__init__(self)
            self.image = pygame.transform.scale(
                pygame.image.load(os.path.join('Assets', 'Imagens', 'bullet2.png')),
                (10, 30))
            self.rect = self.image.get_rect()
            self.rect.center = [x, y]

        def update(self):
            # velocidade que o tiro é disparado
            self.rect.y -= 30
            # limita os disparos na tela
            if self.rect.bottom < 80:
                self.kill()
            # Colisão da bala com os inimigos
            if pygame.sprite.spritecollide(self, enemies, True):
                self.kill()
    #def mostrar_pontos(x, y):
        #pontuacao = font.render('Pontos: ' +str(t), False, 'settings.WHITE')
        #janela.blit(pontuacao, (0, 0))
#====================================================

    ADDENEMY = pygame.USEREVENT + 1
    pygame.time.set_timer(ADDENEMY, 1500)

    # criando grupo sprite
    nave_group = pygame.sprite.Group()
    bullet_group = pygame.sprite.Group()

    enemies = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group()

    # criando o player
    nave = Nave(int(settings.janela_x - 450), settings.janela_y - 50, 3)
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

        # updatando os sprites groups
        bullet_group.update()
        # aliens_group.update()
        enemies.update()

        # Verifica inimigos que saíram da tela
        for enemy in enemies:
            if enemy.rect.top > settings.janela_y:
                nave.life_remaining -= 1
                enemy.kill()
                if nave.life_remaining < 1:
                    tempo_f = tempo_s
                    nave.kill()
                    pygame.mixer.stop()
                    main()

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
        mp = 0

        if tempo_s > mp:
            mp = tempo_s


        pygame.display.update()

    pygame.quit()
#===================

#salve somente quando clicar em 'score' no menu principal após a gameplay
def update_score():
    con = conectar_bd()
    global pont
    if inicializar_pontuacoes_nulas(con):
        jogadores = obter_jogadores(con)
        id = pega_id
        pontuacao = mp
        for i in jogadores:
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

        pontuacao = font.render('Pontos: ' +str(pont), False, 'settings.WHITE')
        janela.blit(pontuacao, (300, 150))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    run3 = False

if __name__ == "__main__":
    
    load_dotenv()
    if menu():
        main()  # Só chama main() se login for bem-sucedido

