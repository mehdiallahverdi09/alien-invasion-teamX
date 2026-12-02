import os

import pygame

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Ship:
    def __init__(self, oyun_ayarlari, screen ):
        self.screen = screen
        self.oyun_ayarlari = oyun_ayarlari


        self.image = pygame.image.load(os.path.join(BASE_DIR, 'images', 'ship.png'))
        eni, hundurluyu = self.image.get_size()
        self.image = pygame.transform.scale(self.image, (60, int(60 * hundurluyu / eni)))
        self.rect = self.image.get_rect()
        self.ekran_rect = self.screen.get_rect()


        self.rect.centerx = self.ekran_rect.centerx
        self.rect.bottom = self.ekran_rect.bottom

        self.center = float(self.rect.centerx)

        self.moving_right = False
        self.moving_left = False
        self.turbo = False
    def update(self):
        speed = self.oyun_ayarlari.ship_speed_factor
        if self.turbo:
            speed *= self.oyun_ayarlari.turbo_multiplier
        if self.moving_right and self.rect.right < self.ekran_rect.right:
            self.center += speed
        if self.moving_left and self.rect.left > 0:
            self.center -= speed
        self.rect.centerx = self.center
    def blitme(self):
        self.screen.blit(self.image, self.rect)