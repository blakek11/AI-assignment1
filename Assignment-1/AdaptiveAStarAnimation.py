import matplotlib.pyplot as plt
import numpy as np
import time
from Grid import Grid
from AdaptiveAStar import AdaptiveAStar  # Ensure correct import

class AdaptiveAStarAnimation:
    def __init__(self, grid, path, start, goal):
        self.grid = grid
        self.path = path
        self.start = start
        self.goal = goal

    def animate(self):
        cmap = plt.cm.colors.ListedColormap(['black', 'gray', 'white', 'red', 'blue', 'green'])
        bounds = [-1.5, -0.5, 0.5, 1.5, 2.5, 3.5, 4.5]
        norm = plt.cm.colors.BoundaryNorm(bounds, cmap.N)

        fig, ax = plt.subplots(figsize=(10, 10))
        grid_display = np.copy(self.grid)  # Copy grid for display

        # Reset any previous goal markers
        grid_display[self.grid == 6] = 1  

        # Mark start and goal
        grid_display[self.start[0], self.start[1]] = 5  # Blue for start
        grid_display[self.goal[0], self.goal[1]] = 6  # Green for goal

        for step, (x, y) in enumerate(self.path):
            grid_display[x, y] = 2  # Mark path in red
            ax.clear()
            ax.imshow(grid_display, cmap=cmap, norm=norm, interpolation='none')
            ax.set_title(f"Adaptive A* Search Animation - Step {step+1}")
            plt.pause(0.1)

        plt.show()