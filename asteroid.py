import pygame
from circleshape import CircleShape
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        return pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += (self.velocity * dt)
        
    def split(self):
        self.kill()
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            angle = random.uniform(20, 50)
            velocity = self.velocity.rotate(angle)
            velocity2 = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            New_Asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
            New_Asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
            New_Asteroid_1.velocity = velocity * 1.2
            New_Asteroid_2.velocity = velocity2 * 1.2
