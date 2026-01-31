from circleshape import CircleShape
from constants import *
import pygame
from logger import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
            super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", (int(self.position.x), int(self.position.y)), self.radius,LINE_WIDTH)
    def update(self, dt):
        self.position.x += self.velocity.x * dt
        self.position.y += self.velocity.y * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            new_movement = self.velocity.rotate(angle)
            new_movement_opposite = self.velocity.rotate(angle * -1) 
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_one = Asteroid(self.position.x, self.position.y, new_radius)
            new_two = Asteroid(self.position.x, self.position.y, new_radius)
            new_one.velocity = new_movement * 1.25
            new_two.velocity = new_movement_opposite * 1.25
            
