import pygame
from player import *
from constants import * 
from logger import log_state

def main():
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    player_one = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    while True:
       log_state()
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               return
       
       player_one.update(dt)

       screen.fill("black")
       player_one.draw(screen)
       pygame.display.flip()
       ret = clock.tick(60)
       dt = ret / 1000

if __name__ == "__main__":
    main()
