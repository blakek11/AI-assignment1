import matplotlib.pyplot as plt
import numpy as np
import time
from Grid import Grid
from AdaptiveAStar import AdaptiveAStar
from AdaptiveAStarAnimation import AdaptiveAStarAnimation
import random

# Load a grid
gridworld = Grid(101)
gridworld.grid = np.load("gridworlds/gridworld_02.npy")

# Function to find a random unblocked start position
def get_random_start(grid):
    while True:
        pos = (random.randint(0, 15), random.randint(0, 15)) #Close to origin
        if grid[pos[0], pos[1]] != -1:
            return pos

# Function to find a random unblocked goal position
def get_random_goal(grid):
    while True:
        pos = (random.randint(85, 100), random.randint(85, 100)) #Close to 101, 101
        if grid[pos[0], pos[1]] != -1:
            return pos

# Select random start and goal positions
start_pos = get_random_start(gridworld.grid)
goal_pos = get_random_goal(gridworld.grid)

# Run Adaptive A*
adaptive_agent = AdaptiveAStar(gridworld, 'high g-value')
path, _, _ = adaptive_agent.find(start_pos, goal_pos)

# Animate if a path is found
if path:
    animator = AdaptiveAStarAnimation(gridworld.grid, path, start_pos, goal_pos)
    animator.animate()
else:
    print("No path found.")
