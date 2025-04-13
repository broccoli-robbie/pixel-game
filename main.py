import pygame
from sys import exit

pygame.init()
pygame.display.set_caption('My Game')
screen = pygame.display.set_mode((1280,720))
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    pygame.display.update()
    clock.tick(60)
