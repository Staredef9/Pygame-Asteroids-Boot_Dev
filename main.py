import pygame
from player import *
from constants import * 
from logger import log_state
from asteroids import * 
from asteroidfield import *
from logger import log_event
import sys
from shot import *





def main():
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids  = pygame.sprite.Group() 
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,updatable, drawable)

    player_one = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    
    ast_field = AsteroidField()

    updatable.add(player_one)
    drawable.add(player_one)

    while True:
       log_state()
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               return
       
       updatable.update(dt)

       for i in asteroids:
           if i.collides_with(player_one):
               log_event("player_hit")
               print("Game Over!")
               sys.exit()
       for i in asteroids:
           for j in shots:
                if i.collides_with(j):
                    log_event("asteroid_shot")
                    i.split()
                    j.kill

       screen.fill("black")
       
       for element in drawable:
           element.draw(screen)
       
       pygame.display.flip()
       ret = clock.tick(60)
       dt = ret / 1000

if __name__ == "__main__":
    main()
