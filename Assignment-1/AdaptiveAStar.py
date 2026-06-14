import heapq
import numpy as np
from Grid import Grid
from BinaryHeap import BinaryHeap  # Using the custom binary heap
from Repeated import Repeated

class AdaptiveAStar:
    def __init__(self, maze, mode="high g-value"):
        self.maze = maze.grid
        self.seen = set()  # Track blocked cells
        self.mode = mode  # Tie-breaking strategy
        self.h_values = {}  # Store updated heuristic values
        self.g_values = {}  # Store g-values for efficiency

    def find(self, startPos, targetPos):
        current = startPos
        max_moves = 0
        cells_passed = 0
        full_path = [startPos]

        while current != targetPos:
            heap = BinaryHeap()
            path_history = {}  # Parent pointers for backtracking
            self.g_values = {current: 0}
            f_start = self.heuristic(current, targetPos)
            heap.insert((f_start, 0, current))
            found_target = False
            counter = 0
            expanded = set()

            while not heap.is_empty():
                _, g, node = heap.extract()
                if node in expanded:
                    continue
                expanded.add(node)
                counter += 1

                if node == targetPos:
                    found_target = True
                    break

                for adj in self.find_adj(node):  # Process neighbors
                    if adj in self.seen:  # Skip known blocked cells
                        continue
                    new_g = self.g_values[node] + 1
                    if adj not in self.g_values or new_g < self.g_values[adj]:
                        self.g_values[adj] = new_g
                        f = new_g + self.heuristic(adj, targetPos)
                        heap.insert((f, new_g, adj))
                        path_history[adj] = node

            cells_passed += counter
            max_moves += 1

            if not found_target:
                return None, max_moves, cells_passed

            whole_path = self.follow_path(path_history, current, targetPos)
            self.update_heuristic(whole_path, targetPos)

            for next_step in whole_path[1:]:
                if self.maze[next_step[0], next_step[1]] == -1:
                    self.seen.add(next_step)
                    break
                full_path.append(next_step)
                current = next_step

        return full_path, max_moves, cells_passed

    def heuristic(self, pointA, pointB):
        if pointA in self.h_values:
            return max(self.h_values[pointA], abs(pointA[0] - pointB[0]) + abs(pointA[1] - pointB[1]))
        return abs(pointA[0] - pointB[0]) + abs(pointA[1] - pointB[1])

    def update_heuristic(self, path, target):
        g_target = len(path) - 1
        for node in path:
            if node not in self.h_values or self.h_values[node] < g_target - self.g_values[node]:
                self.h_values[node] = g_target - self.g_values[node]

    def find_adj(self, position):
        row, col = position
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        return [(row + dr, col + dc) for dr, dc in directions if 0 <= row + dr < self.maze.shape[0] and 0 <= col + dc < self.maze.shape[1] and self.maze[row + dr, col + dc] != -1]

    def follow_path(self, history, beginning, destination):
        path = [destination]
        while path[-1] != beginning:
            path.append(history[path[-1]])
        return path[::-1]