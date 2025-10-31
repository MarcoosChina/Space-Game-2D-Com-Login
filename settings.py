# settings.py

import os

# Configurações da Janela
JANELA_X = 900
JANELA_Y = 640

# Cores (em padrão RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 50, 200)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Fontes
FONT_PATH = 'EightBit.ttf'

# Caminhos dos Assets
ASSETS_DIR = 'Assets'
IMAGENS_DIR = os.path.join(ASSETS_DIR, 'Imagens')
SONS_DIR = os.path.join(ASSETS_DIR, 'Sons')

# Imagens
FUNDO_MENU_IMG = os.path.join(IMAGENS_DIR, 'FundoMenu.png')
FUNDO_BG_IMG = os.path.join(IMAGENS_DIR, 'bg.png')
GAMEOVER_IMG = os.path.join(IMAGENS_DIR, 'Gameover.jpg')
NAVE_IMG = os.path.join(IMAGENS_DIR, 'Ship.png')
BULLET_IMG = os.path.join(IMAGENS_DIR, 'bullet2.png')

# Sons
MUSIC_SND = os.path.join(SONS_DIR, 'Music.mp3')
GAMEOVER_SND = os.path.join(SONS_DIR, 'GameOver.ogg')
MENU_SND = os.path.join(SONS_DIR, 'Menu.ogg')

# Configurações do Jogo
PLAYER_LIFE = 3
PLAYER_SPEED = 30
SHOOT_COOLDOWN = 700 # em milissegundos