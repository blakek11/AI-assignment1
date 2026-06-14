import numpy as np
from Grid import Grid
from CompareAdaptiveAStar import compare_algorithms

if __name__ == "__main__":
    # Create multiple grid instances
    num_grids = 50  # Number of grids to test
    grid_size = 101  # Size of each grid

    worlds = [Grid(grid_size) for _ in range(num_grids)]

    # Run comparison between Repeated A* and Adaptive A*
    results = compare_algorithms(worlds)

    # Print results
    print("\n===== Comparison Results =====")
    print(f"Repeated A* Success Rate: {results['repeated']['success']}/{num_grids}")
    print(f"Adaptive A* Success Rate: {results['adaptive']['success']}/{num_grids}")
    print(f"Average Cells Expanded (Repeated A*): {np.mean(results['repeated']['cells_expanded'])}")
    print(f"Average Cells Expanded (Adaptive A*): {np.mean(results['adaptive']['cells_expanded'])}")
    print("===================================")
