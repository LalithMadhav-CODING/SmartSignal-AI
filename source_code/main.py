import pygame
from environment import Intersection
from agent import TrafficAgent
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Initialize 1 Clone for now
intersection_1 = Intersection(1, (400, 300))
agent_1 = TrafficAgent(intersection_1)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Simulate random car arrivals (The "Environment" changes)
    intersection_1.lanes["E"] += random.randint(0, 1)
    
    # The Agent acts!
    new_state = agent_1.sense_and_act()
    intersection_1.set_signal(new_state)

    # Drawing (Basic visualization for the Bonus)
    screen.fill((50, 50, 50)) # Grey Road
    # Draw your lights and car counts here...
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()