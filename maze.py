"""
Maze generator with seed support and difficulty levels
"""
import random
from enum import Enum
from typing import List, Tuple


class Difficulty(Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class MazeGenerator:
    def __init__(self, width: int, height: int, seed: int, difficulty: Difficulty):
        self.width = width
        self.height = height
        self.seed = seed
        self.difficulty = difficulty
        self.maze = []
        
    def generate(self) -> List[List[int]]:
        """Generate maze using recursive backtracking algorithm"""
        random.seed(self.seed)
        
        # Initialize maze with walls (1 = wall, 0 = path)
        self.maze = [[1 for _ in range(self.width * 2 + 1)] for _ in range(self.height * 2 + 1)]
        
        # Start position
        start_x, start_y = 0, 0
        self.maze[start_y * 2 + 1][start_x * 2 + 1] = 0
        
        # Stack for backtracking
        stack = [(start_x, start_y)]
        visited = {(start_x, start_y)}
        
        while stack:
            x, y = stack[-1]
            
            # Get unvisited neighbors
            neighbors = self._get_unvisited_neighbors(x, y, visited)
            
            if neighbors:
                # Choose random neighbor
                nx, ny = random.choice(neighbors)
                
                # Remove wall between current cell and chosen neighbor
                wall_x = x * 2 + 1 + (nx - x)
                wall_y = y * 2 + 1 + (ny - y)
                self.maze[wall_y][wall_x] = 0
                
                # Mark neighbor as path
                self.maze[ny * 2 + 1][nx * 2 + 1] = 0
                
                visited.add((nx, ny))
                stack.append((nx, ny))
            else:
                stack.pop()
        
        # Add difficulty-based modifications
        self._apply_difficulty()
        
        # Ensure entrance and exit
        self.maze[1][0] = 0  # Entrance (top-left)
        self.maze[self.height * 2 - 1][self.width * 2] = 0  # Exit (bottom-right)
        
        return self.maze
    
    def _get_unvisited_neighbors(self, x: int, y: int, visited: set) -> List[Tuple[int, int]]:
        """Get list of unvisited neighboring cells"""
        neighbors = []
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # Up, Right, Down, Left
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if (0 <= nx < self.width and 0 <= ny < self.height and 
                (nx, ny) not in visited):
                neighbors.append((nx, ny))
        
        return neighbors
    
    def _apply_difficulty(self):
        """Modify maze based on difficulty level"""
        if self.difficulty == Difficulty.EASY:
            # Add some extra paths to make it easier
            self._add_extra_paths(0.15)
        elif self.difficulty == Difficulty.HARD:
            # Remove some paths to make it harder
            self._add_extra_paths(0.05)
        else:  # MEDIUM
            self._add_extra_paths(0.10)
    
    def _add_extra_paths(self, ratio: float):
        """Randomly remove some walls to create alternative paths"""
        walls_to_remove = int((self.width * self.height) * ratio)
        
        for _ in range(walls_to_remove):
            # Find a random wall that can be removed
            for attempt in range(50):  # Limit attempts
                y = random.randint(1, len(self.maze) - 2)
                x = random.randint(1, len(self.maze[0]) - 2)
                
                # Only remove walls between paths
                if self.maze[y][x] == 1:
                    neighbors_path = 0
                    for dy, dx in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < len(self.maze) and 0 <= nx < len(self.maze[0]):
                            if self.maze[ny][nx] == 0:
                                neighbors_path += 1
                    
                    if neighbors_path >= 2:
                        self.maze[y][x] = 0
                        break
    
    def to_ascii(self) -> str:
        """Convert maze to ASCII representation for preview"""
        ascii_maze = []
        for row in self.maze:
            line = ""
            for cell in row:
                line += "█" if cell == 1 else " "
            ascii_maze.append(line)
        return "\n".join(ascii_maze)