import pygame
import os
import random

# classe dos inimigos
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super(Enemy, self).__init__()
        self.surf = pygame.transform.scale(
            pygame.image.load(os.path.join('Assets', 'Imagens', "Enemy" + str(random.randint(1, 4)) + ".png")), (75, 75))
        # A posicao inicial e gerada aleatoriamente, assim como a velocidade
        self.rect = self.surf.get_rect(
            center=(
                random.randint(0, 840),
                random.randint(-500, -200),
            )
        )
        self.speed = random.randint(5, 20)

    def update(self):
        self.rect.y += self.speed
