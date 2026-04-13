import pygame
import random

# Constants for the simulation
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

class Intersection:
    def __init__(self, id, position):
        self.id = id
        self.pos = position  # (x, y) coordinates
        self.state = "NS_GREEN" # Initial state: North-South is Green
        # Percepts: Count of cars in each lane
        self.lanes = {"N": 0, "S": 0, "E": 0, "W": 0} 

    def update_lanes(self, new_counts):
        self.lanes.update(new_counts)

    def set_signal(self, new_state):
        self.state = new_state