# Snake Game with Multiple AI Algorithms

A modular Snake game implementation with support for multiple AI algorithms including Deep Q-Learning, A* pathfinding, and more.

## Files

- **`home.py`** - Core Snake game engine with reusable methods
- **`reinforcement.py`** - Deep Q-Learning (DQN) implementation
- **`astar_algorithm.py`** - A* pathfinding algorithm
- **`algorithm_template.py`** - Template for implementing new algorithms
- **`requirements.txt`** - Required Python packages

## Architecture

All algorithms inherit from `SnakeGame` in `home.py`, which provides:

### Reusable Methods:
- `add_segment()` - Add body segment
- `move_body()` - Move body segments
- `move()` - Move head
- `set_direction(direction)` - Set direction with validation
- `turn_right(direction)` - Get/set right turn direction
- `turn_left(direction)` - Get/set left turn direction
- `get_next_position(direction)` - Calculate next position
- `is_collision(position)` - Check collision at position
- `check_collision()` - Check current collision
- `spawn_food()` - Spawn food randomly
- `update_score()` - Update score display

### Game State:
- `self.head` - Snake head turtle
- `self.food` - Food turtle
- `self.segments` - List of body segments
- `self.score`, `self.high_score` - Score tracking

## Setup

Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### 1. Play Manually
```bash
python home.py
```
Controls: WASD or Arrow keys

### 2. Train Deep Q-Learning Agent
```bash
python reinforcement.py
```

Watch trained AI:
```bash
python reinforcement.py play
```

### 3. Run A* Pathfinding
```bash
python astar_algorithm.py
```

### 4. Create Your Own Algorithm

Copy `algorithm_template.py` and implement `choose_action()`:

```python
from home import SnakeGame

class MySnakeAlgorithm(SnakeGame):
    def __init__(self):
        super().__init__()
        self.game_over = False
    
    def choose_action(self):
        # Your algorithm here
        # Use self.get_next_position(), self.is_collision(), etc.
        # Set direction with self.set_direction()
        pass
    
    def run_algorithm(self):
        while not self.game_over:
            self.window.update()
            self.choose_action()
            
            # Food eating logic
            if self.head.distance(self.food) < 20:
                self.spawn_food()
                self.add_segment()
                self.score += 10
                self.update_score()
            
            # Movement
            self.move_body()
            self.move()
            
            # Collision check
            if self.check_collision():
                self.game_over = True
```

## Algorithm Comparison

| Algorithm | Description | Pros | Cons |
|-----------|-------------|------|------|
| **Manual** | Human player | Fun, adaptive | Requires input |
| **Greedy** | Move toward food | Simple, fast | Gets trapped easily |
| **A*** | Optimal pathfinding | Finds shortest path | Doesn't plan ahead for body |
| **DQN** | Deep reinforcement learning | Learns patterns | Requires training |

## Implementing New Algorithms

Suggested algorithms to implement:
1. **BFS/DFS** - Breadth/Depth first search
2. **Hamiltonian Cycle** - Never loses (guaranteed path)
3. **Genetic Algorithm** - Evolve snake behavior
4. **NEAT** - Neuroevolution
5. **Q-Learning** - Tabular RL
6. **Policy Gradient** - REINFORCE, PPO

All algorithms use the same base game from `home.py` - no code duplication!

## DQN Details

**State Representation (11 features):**
- Danger detection (3): straight, right, left
- Current direction (4): up, down, left, right  
- Food location (4): up, down, left, right relative to head

**Actions (3):**
- 0: Continue straight
- 1: Turn right
- 2: Turn left

**Rewards:**
- +10: Eating food
- -10: Collision
- +0.1/-0.1: Moving closer/away from food

**Hyperparameters:**
- Gamma: 0.95 (discount factor)
- Epsilon: 1.0 → 0.01 (exploration decay)
- Learning rate: 0.001
- Batch size: 64
- Hidden layer: 256 neurons

Training: ~500 episodes, 10-30 minutes
# snake-game
