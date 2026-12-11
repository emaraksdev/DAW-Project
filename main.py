import pygame, math, numpy as np, sounddevice as sd

#pygame setup

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True
cookie_img = pygame.image.load("cookie.png").convert_alpha()
x = 0
y = 0

class Widget:
    def __init__(self, rect):
        self.rect = pygame.Rect(rect)

    def handle_event(self, event):
        return False

    def draw(self, surf):
        pass

while running:

    screen.blit(cookie_img, (x, y))

    y += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
pygame.quit()