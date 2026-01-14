"""
A* Pathfinding Algorithm for Snake Game
Uses A* search to find optimal path to food
"""

import time
import heapq
from home import SnakeGame


class SnakeGameAStar(SnakeGame):
    """Snake game controlled by A* pathfinding algorithm"""
    
    def __init__(self, delay=0.05):
        super().__init__()
        self.delay = delay
        self.game_over = False
        self.path = []
    
    def heuristic(self, pos1, pos2):
        """Manhattan distance heuristic"""
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def get_neighbors(self, pos):
        """Get valid neighboring positions"""
        x, y = pos
        neighbors = []
        
        for dx, dy, direction in [(0, 20, "up"), (0, -20, "down"), 
                                   (-20, 0, "left"), (20, 0, "right")]:
            new_pos = (x + dx, y + dy)
            if not self.is_collision(new_pos):
                neighbors.append((new_pos, direction))
        
        return neighbors
    
    def a_star_search(self, start, goal):
        """
        A* pathfinding algorithm
        Returns list of directions to reach goal
        """
        # Snap positions to grid
        start = (int(start[0] // 20) * 20, int(start[1] // 20) * 20)
        goal = (int(goal[0] // 20) * 20, int(goal[1] // 20) * 20)
        
        # Priority queue: (f_score, position, path)
        frontier = [(0, start, [])]
        explored = set()
        
        while frontier:
            f_score, current, path = heapq.heappop(frontier)
            
            if current in explored:
                continue
            
            explored.add(current)
            
            # Found goal
            if current == goal:
                return path
            
            # Explore neighbors
            for neighbor, direction in self.get_neighbors(current):
                if neighbor not in explored:
                    g_score = len(path) + 1
                    h_score = self.heuristic(neighbor, goal)
                    f_score = g_score + h_score
                    
                    new_path = path + [direction]
                    heapq.heappush(frontier, (f_score, neighbor, new_path))
        
        # No path found, return empty list
        return []
    
    def choose_action(self):
        """Use A* to find path to food"""
        # Recalculate path if we don't have one or reached the food
        if not self.path or self.head.distance(self.food) < 20:
            start = (self.head.xcor(), self.head.ycor())
            goal = (self.food.xcor(), self.food.ycor())
            self.path = self.a_star_search(start, goal)
        
        # Follow the path
        if self.path:
            next_direction = self.path.pop(0)
            self.set_direction(next_direction)
        else:
            # No path found - try to survive by avoiding walls
            # Try directions in order of preference
            for direction in ["up", "right", "down", "left"]:
                next_pos = self.get_next_position(direction)
                if not self.is_collision(next_pos):
                    self.set_direction(direction)
                    break
    
    def run_algorithm(self):
        """Main game loop with A* control"""
        print("Starting A* Snake Game")
        print("Green path shows A* planned route")
        
        while not self.game_over:
            self.window.update()
            
            # Let A* choose next move
            self.choose_action()
            
            # Check collision with food
            if self.head.distance(self.food) < 20:
                self.spawn_food()
                self.add_segment()
                self.score += 10
                
                if self.score > self.high_score:
                    self.high_score = self.score
                
                self.update_score()
                print(f"Score: {self.score}")
                
                # Clear path to recalculate
                self.path = []
            
            # Move snake
            self.move_body()
            self.move()
            
            # Check for collision
            if self.check_collision():
                print(f"Game Over! Final Score: {self.score}")
                print(f"The A* algorithm found paths but got trapped!")
                self.game_over = True
            
            time.sleep(self.delay)


if __name__ == "__main__":
    game = SnakeGameAStar(delay=0.1)
    game.run_algorithm()
