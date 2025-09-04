import pygame
import sys
import automata

pygame.init()

screenWidth = 1800
screenHeight = 1000
screen = pygame.display.set_mode((screenWidth, screenHeight))

clock = pygame.time.Clock()
isRunning = True


automataObj = automata.Automata(screen)


while isRunning:
    time_delta = clock.tick(60)/1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_RIGHT:
                automataObj.wolframIndex += 1
                automataObj.drawAutomataArray(automataObj.wolframIndex)
            if event.key == pygame.K_LEFT:
                automataObj.wolframIndex -= 1
                automataObj.drawAutomataArray(automataObj.wolframIndex)
    pygame.display.update()