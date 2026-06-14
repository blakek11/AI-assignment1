from AdaptiveAStar import AdaptiveAStar
from Repeated import Repeated
from Grid import Grid

def compare_algorithms(grid, start, goal):
    repeated = Repeated(grid, start, goal)
    adaptive = AdaptiveAStar(grid, start, goal)
    
    print("Running Repeated Forward A*")
    path_repeated = repeated.search()
    print(f"Repeated A* Path: {path_repeated}")
    
    print("Running Adaptive A*")
    path_adaptive = adaptive.search()
    print(f"Adaptive A* Path: {path_adaptive}")
    
    return path_repeated, path_adaptive

if __name__ == "__main__":
    test_grid = Grid(10, 10)  # Example 10x10 grid
    test_grid.generate_random_obstacles()
    start, goal = (0, 0), (9, 9)
    compare_algorithms(test_grid.grid, start, goal)
