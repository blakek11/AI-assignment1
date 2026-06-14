import random
import matplotlib.pyplot as plt
import numpy as np
from Grid import Grid
from Repeated import Repeated

class AStarAnimation:
    def __init__(self, grid, path, start, goal):
        self.grid = grid
        self.path = path
        self.start = start  # Explicitly pass start and goal
        self.goal = goal
    
    def animate(self):
        cmap = plt.cm.colors.ListedColormap(['black', 'gray', 'white', 'red', 'blue', 'green'])
        bounds = [-1.5, -0.5, 0.5, 1.5, 2.5, 3.5, 4.5]
        norm = plt.cm.colors.BoundaryNorm(bounds, cmap.N)

        fig, ax = plt.subplots(figsize=(10, 10))
        grid_display = np.copy(self.grid)  # Make a copy of the grid to display

        # Ensure only one goal is marked
        grid_display[self.grid == 6] = 1  # Reset any pre-existing goal markers
        
        # Mark the start and goal on the grid (avoiding overwriting the path)
        grid_display[self.start[0], self.start[1]] = 5  # Blue for the start
        grid_display[self.goal[0], self.goal[1]] = 6  # Green for the goal

        for step, (x, y) in enumerate(self.path):
            grid_display[x, y] = 2  # Mark the current path in red
            ax.clear()
            ax.imshow(grid_display, cmap=cmap, norm=norm, interpolation='none')
            ax.set_title(f"A* Search Animation - Step {step+1}")
            plt.pause(0.1)
        
        
        plt.show()

def get_valid_start_goal(grid):
    # Ensure that the start position is near (0,0) and goal near (100,100)
    size = grid.shape[0]
    
    while True:
        start = (random.randint(0, 15), random.randint(0, 15))  # Closer to (0,0)
        goal = (random.randint(size-15, size-1), random.randint(size-15, size-1))  # Closer to (100,100)
        
        # Check if both start and goal are unblocked (i.e., value 1 in grid)
        if grid[start[0], start[1]] != -1 and grid[goal[0], goal[1]] != -1 and start != goal:
            return start, goal

def main():
    # Load a single gridworld file
    gridworld = Grid(101)  # Set grid size to 101x101
    gridworld.grid = np.load("gridworlds/gridworld_00.npy")

    # Ensure valid start and goal positions (unblocked cells)
    start_pos, goal_pos = get_valid_start_goal(gridworld.grid)
   
    # Run A* search on the selected gridworld
    astar_agent = Repeated(gridworld, 'high g-value')
    path, _, _ = astar_agent.find(start_pos, goal_pos)

    if path:
        animator = AStarAnimation(gridworld.grid, path, start_pos, goal_pos)
        animator.animate()
    else:
        print("No path found.")


    # Run Backward A* search on the selected gridworld
    astar_agent = Repeated(gridworld, 'high g-value')
    path, _, _ = astar_agent.find(goal_pos, start_pos)

    if path:
        animator = AStarAnimation(gridworld.grid, path, goal_pos, start_pos)
        animator.animate()
    else:
        print("No path found.")

if __name__ == "__main__":
    main()
