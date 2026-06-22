from idlelib import window

import pygame

print('Setup Start')
pygame.init()
window = pygame.display.set_mode(size=(600, 480))
print('Setup End')

print('loop start')
while True:

    # Check for al events

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # Close
            quit()  # end pygame
