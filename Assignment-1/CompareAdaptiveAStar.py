import numpy as np
from Grid import Grid
from Repeated import Repeated
from AdaptiveAStar import AdaptiveAStar

def get_valid_start_goal(grid_obj):
    size = grid_obj.size  
    while True:
        start = (np.random.randint(0, 10), np.random.randint(0, 10))  
        goal = (np.random.randint(size-10, size-1), np.random.randint(size-10, size-1))  

        if grid_obj.grid[start] != -1 and grid_obj.grid[goal] != -1 and start != goal:
            return start, goal


def compare_algorithms(worlds):  
    results = {
        'repeated': {'cells_expanded': [], 'success': 0},
        'adaptive': {'cells_expanded': [], 'success': 0}
    }

    for world in worlds:
        start_pos, goal_pos = get_valid_start_goal(world)  

        repeated_agent = Repeated(world, 'high g-value')
        path_repeated, _, cells_repeated = repeated_agent.find(start_pos, goal_pos) 
        if path_repeated:
            results['repeated']['success'] += 1
        results['repeated']['cells_expanded'].append(cells_repeated)

        adaptive_agent = AdaptiveAStar(world, 'high g-value')
        path_adaptive, _, cells_adaptive = adaptive_agent.find(start_pos, goal_pos)  # FIXED: Corrected function name
        if path_adaptive:
            results['adaptive']['success'] += 1
        results['adaptive']['cells_expanded'].append(cells_adaptive)

    return results
