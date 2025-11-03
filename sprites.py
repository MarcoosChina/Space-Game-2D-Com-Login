import pygame
import os
import random
import settings

# Definindo cores (usadas pelas classes)
red = (255, 0, 0)
green = (0, 255, 0)

# Classe dos inimigos
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super(Enemy, self).__init__()
        self.surf = pygame.transform.scale(
            pygame.image.load(os.path.join('Assets', 'Imagens', "Enemy" + str(random.randint(1, 4)) + ".png")), (75, 75))
        # A posição inicial é gerada aleatoriamente, assim como a velocidade
        self.rect = self.surf.get_rect(
            center=(
                random.randint(0, 840),
                random.randint(-500, -200),
            )
        )
        self.speed = random.randint(5, 20)

    def update(self):
        self.rect.y += self.speed

# Classe da nave
class Nave(pygame.sprite.Sprite):
    def __init__(self, x, y, life):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(pygame.image.load(os.path.join('Assets', 'Imagens', 'Ship.png')), (55, 55))
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.life_start = life
        self.life_remaining = life
        self.last_shot = pygame.time.get_ticks()
        self.shoot = False  # Flag para indicar se deve atirar

    def update(self):
        vel = 30
        CD = 700  # Cooldown dos tiros
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT] and self.rect.x > 10:
            self.rect.x -= vel
        if key[pygame.K_RIGHT] and self.rect.x <= 840:
            self.rect.x += vel
        if key[pygame.K_UP] and self.rect.y >= 400:
            self.rect.y -= vel
        if key[pygame.K_DOWN] and self.rect.y <= 540:
            self.rect.y += vel
        if key[pygame.K_m]:
            pygame.mixer.pause()
        if key[pygame.K_n]:
            pygame.mixer.unpause()
        time_now = pygame.time.get_ticks()
        if key[pygame.K_SPACE] and time_now - self.last_shot > CD:
            self.shoot = True  # Sinaliza para criar tiro em game()
            self.last_shot = time_now
        else:
            self.shoot = False
        # Desenho da barra de vida movido para game()

# Classe do tiro da nave
class Bullets(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.scale(pygame.image.load(os.path.join('Assets', 'Imagens', 'bullet2.png')), (10, 30))
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]

    def update(self):
        self.rect.y -= 30
        if self.rect.bottom < 80:
            self.kill()
        # Colisão será tratada em game()
