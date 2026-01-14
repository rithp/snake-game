# Building New Algorithms - Quick Guide

This guide shows you how to create new AI algorithms for the Snake game using the modular `home.py` base.

## Step 1: Copy the Template

```bash
cp algorithm_template.py my_algorithm.py
```

## Step 2: Understand Available Methods

### From `home.py` (SnakeGame class):

#### Movement & Direction
```python
self.set_direction(direction)           # Set direction: "up", "down", "left", "right"
self.turn_right(direction=None)         # Turn right (or get right direction)
self.turn_left(direction=None)          # Turn left (or get left direction)
self.move()                             # Move head in current direction
self.move_body()                        # Move body segments
```

#### Position & Collision
```python
self.get_next_position(direction=None)  # Returns (x, y) for next position
self.is_collision(position=None)        # Check if position causes collision
self.check_collision()                  # Check current head position
```

#### Game State
```python
self.head.xcor(), self.head.ycor()      # Head position
self.head.direction                     # Current direction
self.food.xcor(), self.food.ycor()      # Food position
self.segments                           # List of body segments
self.score, self.high_score             # Scores
```

#### Game Management
```python
self.add_segment()                      # Add body segment
self.spawn_food()                       # Spawn new food
self.update_score()                     # Update score display
```

## Step 3: Implement `choose_action()`

This method is called every frame. Set the snake's direction based on your algorithm.

### Example: Random Walk
```python
def choose_action(self):
    import random
    directions = ["up", "down", "left", "right"]
    
    # Try random directions until we find a safe one
    for _ in range(4):
        direction = random.choice(directions)
        next_pos = self.get_next_position(direction)
        if not self.is_collision(next_pos):
            self.set_direction(direction)
            break
```

### Example: BFS to Food
```python
def choose_action(self):
    from collections import deque
    
    start = (self.head.xcor(), self.head.ycor())
    goal = (self.food.xcor(), self.food.ycor())
    
    # BFS
    queue = deque([(start, [])])
    visited = {start}
    
    while queue:
        pos, path = queue.popleft()
        
        if pos == goal:
            if path:
                self.set_direction(path[0])
            return
        
        for direction in ["up", "down", "left", "right"]:
            next_pos = self.get_next_position(direction)
            if next_pos not in visited and not self.is_collision(next_pos):
                visited.add(next_pos)
                queue.append((next_pos, path + [direction]))
```

## Step 4: Implement `run_algorithm()`

The main game loop. Usually follows this pattern:

```python
def run_algorithm(self):
    self.game_over = False
    
    while not self.game_over:
        self.window.update()
        
        # Your algorithm chooses direction
        self.choose_action()
        
        # Check if ate food
        if self.head.distance(self.food) < 20:
            self.spawn_food()
            self.add_segment()
            self.score += 10
            self.update_score()
            print(f"Score: {self.score}")
        
        # Move snake
        self.move_body()
        self.move()
        
        # Check collision
        if self.check_collision():
            print(f"Game Over! Score: {self.score}")
            self.game_over = True
        
        time.sleep(self.delay)  # Control speed
```

## Complete Example: Follow Wall Algorithm

```python
"""Wall-following algorithm for Snake"""
import time
from home import SnakeGame

class SnakeGameWallFollow(SnakeGame):
    def __init__(self):
        super().__init__()
        self.game_over = False
        self.delay = 0.1
    
    def choose_action(self):
        # Always try to turn right (wall-following)
        right_dir = self.turn_right(self.head.direction)
        right_pos = self.get_next_position(right_dir)
        
        if not self.is_collision(right_pos):
            self.set_direction(right_dir)
        else:
            # Can't turn right, try straight
            straight_pos = self.get_next_position(self.head.direction)
            if not self.is_collision(straight_pos):
                # Keep current direction
                pass
            else:
                # Can't go straight, turn left
                left_dir = self.turn_left(self.head.direction)
                self.set_direction(left_dir)
    
    def run_algorithm(self):
        while not self.game_over:
            self.window.update()
            self.choose_action()
            
            if self.head.distance(self.food) < 20:
                self.spawn_food()
                self.add_segment()
                self.score += 10
                self.update_score()
            
            self.move_body()
            self.move()
            
            if self.check_collision():
                self.game_over = True
            
            time.sleep(self.delay)

if __name__ == "__main__":
    game = SnakeGameWallFollow()
    game.run_algorithm()
```

## Algorithm Ideas

### Pathfinding
- **A*** (already implemented)
- **BFS** - Breadth-first search
- **DFS** - Depth-first search
- **Dijkstra** - Weighted pathfinding
- **Hamiltonian Cycle** - Guaranteed win path

### Learning-Based
- **DQN** (already implemented)
- **Q-Learning** - Tabular reinforcement learning
- **Genetic Algorithm** - Evolve weights/behaviors
- **NEAT** - Neuroevolution
- **PPO/A2C** - Policy gradient methods

### Rule-Based
- **Greedy** (in template)
- **Wall Following** (above)
- **Spiral Pattern** - Follow predefined pattern
- **Longest Path** - Maximize path length to avoid trapping

### Hybrid
- **A* + Safety Check** - Pathfind but avoid trapping
- **Neural Network + Pathfinding** - Use NN to choose which pathfinding to use
- **Ensemble** - Combine multiple algorithms

## Tips

1. **Test incrementally** - Start simple, add complexity
2. **Use helper methods** - Don't reimplement collision detection
3. **Print debug info** - Use `print()` to track what your algorithm is doing
4. **Adjust speed** - Use `self.delay` to control visualization speed
5. **Handle edge cases** - What if there's no safe move?

## Common Patterns

### Safety Check
```python
def is_move_safe(self, direction):
    next_pos = self.get_next_position(direction)
    return not self.is_collision(next_pos)
```

### Find All Safe Moves
```python
def get_safe_moves(self):
    safe = []
    for direction in ["up", "down", "left", "right"]:
        if self.is_move_safe(direction):
            safe.append(direction)
    return safe
```

### Distance to Food
```python
def distance_to_food(self):
    return self.head.distance(self.food)
```

### Grid Position
```python
def get_grid_position(self):
    x = int(self.head.xcor() // 20) * 20
    y = int(self.head.ycor() // 20) * 20
    return (x, y)
```

## Running Your Algorithm

```bash
python my_algorithm.py
```

Or add to `compare_algorithms.py` for easy selection!

## No Code Duplication!

Everything uses `home.py` as the base - you only write algorithm logic, never game mechanics!
