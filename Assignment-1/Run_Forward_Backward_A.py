import random
import matplotlib.pyplot as plt
import numpy as np
import os
import time
from Grid import Grid
from BinaryHeap import BinaryHeap

class Repeated:
    def __init__(self, maze, mode="high g-value"):
        self.maze = maze.grid
        self.seen = set()  # Track blocked cells
        self.mode = mode  # Use for tie-breaking strategies
        self.number = 10**6  # Multiplier to prevent negative f-values

    def find(self, startPos, targetPos, backwards=False):
        if backwards:
            startPos, targetPos = targetPos, startPos
        
        current = startPos
        max_moves = 0 
        cells_passed = 0
        full_path = [startPos]
        heap = BinaryHeap()  # Use BinaryHeap instead of heapq

        while current != targetPos:
            heap = BinaryHeap()  # Priority queue
            path_history = {}  # Parent pointers
            g_costs = {current: 0}
            counter = 0  # Cells processed

            f_start = self.estimate_distance(current, targetPos)
            heap.insert(self.priority(f_start, 0, current))
            found_target = False
            
            while not heap.is_empty():
                _, node = heap.extract()
                counter += 1

                if node == targetPos:
                    found_target = True
                    break

                for adj in self.find_adj(node):
                    if adj in self.seen:  # Skip known blocked cells
                        continue
                    new_g = g_costs[node] + 1  # Cost incremented by one to next cell
                    if adj not in g_costs or new_g < g_costs[adj]:
                        g_costs[adj] = new_g
                        f = new_g + self.estimate_distance(adj, targetPos)
                        heap.insert(self.priority(f, new_g, adj))
                        path_history[adj] = node
            
            cells_passed += counter
            max_moves += 1

            if not found_target:
                return None, max_moves, cells_passed
            
            whole_path = self.follow_path(path_history, current, targetPos)
            go = True

            for next_step in whole_path[1:]:  # Skip the current position
                if self.maze[next_step[0], next_step[1]] == -1:
                    self.seen.add(next_step)
                    go = False
                    break
                full_path.append(next_step)
                current = next_step
            if go:
                return full_path, max_moves, cells_passed
            
        return full_path, max_moves, cells_passed

    def estimate_distance(self, pointA, pointB):  # Manhattan distance
        return abs(pointA[0] - pointB[0]) + abs(pointA[1] - pointB[1])

    def priority(self, f_val, g_val, location):  # Tie breaker for the priority queue
        if self.mode == "high g-value":
            return (self.number * f_val - g_val, location)
        else:
            return (self.number * f_val + g_val, location)
    
    def find_adj(self, position):  # Check neighboring cell validation
        adjacent = []
        row, col = position
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < self.maze.shape[0] and 0 <= new_col < self.maze.shape[1]:
                adjacent.append((new_row, new_col))
        return adjacent
    
    def follow_path(self, history, beginning, destination):
        reversed_path = [destination]
        while reversed_path[-1] != beginning:  # Works its way backwards from target to start
            reversed_path.append(history[reversed_path[-1]])
        return reversed_path[::-1]

    def generate_random_start_position(self):
        """Generate a random valid position that is not blocked."""
        while True:         
            row = random.randint(0, 15)
            col = random.randint(0, 15)
            if self.maze[row, col] != -1:  # Ensure the cell is not blocked
                return (row, col)
            
    def generate_random_goal_position(self):
        """Generate a random valid position that is not blocked."""
        while True:         
            row = random.randint(self.maze.shape[1] - 15, self.maze.shape[1] - 1)
            col = random.randint(self.maze.shape[1] - 15, self.maze.shape[1] - 1)
            if self.maze[row, col] != -1:  # Ensure the cell is not blocked
                return (row, col)
            
def compare(worlds):
    strategy = {
        'forward': {'counts': [], 'wins': 0},
        'backwards': {'counts': [], 'wins': 0}
    }

    for world in worlds:
        # Randomly generate start and goal positions
        forward_agent = Repeated(world, 'high g-value')
        start = forward_agent.generate_random_start_position()
        goal = forward_agent.generate_random_goal_position()

        # Ensure start and goal are not the same
        while start == goal:
            goal = forward_agent.generate_random_goal_position()
        
        print(f"Start: {start}, Goal: {goal}")  # Print to check the positions
        
        forward_agent = Repeated(world, 'high g-value')
        path_forward, _, cells_expanded_forward = forward_agent.find(start, goal)
        if path_forward is not None:
            strategy['forward']['wins'] += 1
        strategy['forward']['counts'].append(cells_expanded_forward)
        
        backward_agent = Repeated(world, 'high g-value')
        path_backward, _, cells_expanded_backward = backward_agent.find(start, goal, backwards=True)
        if path_backward is not None:
            strategy['backwards']['wins'] += 1
        strategy['backwards']['counts'].append(cells_expanded_backward)
    
    average_forward = sum(strategy['forward']['counts']) / len(strategy['forward']['counts'])
    average_backwards = sum(strategy['backwards']['counts']) / len(strategy['backwards']['counts'])
    
    print("Forward A*:") 
    print(f"Successful paths: {strategy['forward']['wins']}")
    print(f"Average cells expanded: {average_forward:.0f}")
    print("\nBackward A*:") 
    print(f"Successful paths: {strategy['backwards']['wins']}")
    print(f"Average cells expanded: {average_backwards:.0f}")
    
    if strategy['forward']['wins'] == strategy['backwards']['wins']:
        print("Both algorithms completed the same number of mazes.")
    else:
        print("Mismatch in completed mazes! Debugging required.")
    
    if average_backwards < average_forward:
        print(f"\nBackward A* saves {abs(average_backwards - average_forward):.0f} checks ({abs(average_backwards / average_forward - 1) * 100:.1f}% better)")
    else:
        print(f"\nForward A* saves {abs(average_backwards - average_forward):.0f} checks ({abs(average_forward / average_backwards - 1) * 100:.1f}% better)")

if __name__ == "__main__":
    loaded = [Grid(101) for _ in range(50)]
    for i, maze in enumerate(loaded):
        maze.grid = np.load(f"gridworlds/gridworld_{i:02d}.npy")

    compare(loaded)
