import pygame
import random
import math
import time
import os

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Car Game")
    # carImg = pygame.image.load("car.png")
    carX = 400
    carY = 450
    carX_change = 0

    running = True
    while running:
        screen.fill((0, 0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    carX_change = -5
                if event.key == pygame.K_RIGHT:
                    carX_change = 5
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    carX_change = 0
        carX += carX_change
        # 画矩形当车子
        pygame.draw.rect(screen, (255, 0, 0), (carX, carY, 60, 40))
        pygame.display.update()
    pygame.quit()
