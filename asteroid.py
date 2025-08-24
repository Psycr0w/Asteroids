import pygame
import random
from constants import ASTEROID_MIN_RADIUS
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, radius=self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            base_angle = random.uniform(20, 50)
            vel1 = self.velocity.rotate(base_angle) * 1.2
            vel2 = self.velocity.rotate(-base_angle) * 1.2
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            rock1 = Asteroid(self.position.x, self.position.y, new_radius)
            rock1.velocity = vel1
            rock2 = Asteroid(self.position.x, self.position.y, new_radius)
            rock2.velocity = vel2
