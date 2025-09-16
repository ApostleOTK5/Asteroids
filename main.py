import sys
import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    

    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    Asteroid.containers = (asteroids,updatable,drawable) 
    Player.containers = (updatable,drawable)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    running  = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.detect_collisions(player):
                print("Game over!")
                sys.exit()
        
            for shot in shots:
                if asteroid.detect_collisions(shot):
                    shot.kill()
                    asteroid.split()
        
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)


        pygame.display.flip()

        dt = clock.tick(60)/1000
    pygame.quit()

if __name__ == "__main__":
    main()
