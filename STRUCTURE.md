# Project Structure

```
Snake/
│
├── home.py                    # Core game engine (BASE CLASS)
│   └── SnakeGame             # All game logic, no duplication
│       ├── Movement methods
│       ├── Collision detection
│       ├── Direction helpers
│       └── Game state management
│
├── Algorithm Implementations (All inherit from SnakeGame)
│   │
│   ├── reinforcement.py      # Deep Q-Learning (DQN)
│   │   └── SnakeGameRL extends SnakeGame
│   │       ├── get_state() → 11 features
│   │       ├── step() → take action, get reward
│   │       └── DQNAgent → Neural network
│   │
│   ├── astar_algorithm.py    # A* Pathfinding
│   │   └── SnakeGameAStar extends SnakeGame
│   │       ├── a_star_search() → find path
│   │       ├── heuristic() → Manhattan distance
│   │       └── choose_action() → follow path
│   │
│   └── algorithm_template.py # Template/Greedy example
│       └── SnakeGameAlgorithm extends SnakeGame
│           └── choose_action() → your algorithm here
│
├── Tools & Documentation
│   ├── compare_algorithms.py # Run/compare algorithms
│   ├── README.md             # Project overview
│   ├── ALGORITHM_GUIDE.md    # How to build algorithms
│   └── requirements.txt      # Dependencies
│
└── Future Algorithms (Easy to add!)
    ├── bfs_algorithm.py      # Breadth-first search
    ├── genetic_algorithm.py  # Genetic/evolutionary
    ├── hamiltonian_cycle.py  # Perfect solution
    └── your_algorithm.py     # Your creation!
```

## Inheritance Hierarchy

```
SnakeGame (home.py)
    │
    ├─ SnakeGameRL (reinforcement.py)
    │   └─ Adds: RL state/reward system
    │
    ├─ SnakeGameAStar (astar_algorithm.py)
    │   └─ Adds: A* pathfinding
    │
    ├─ SnakeGameAlgorithm (algorithm_template.py)
    │   └─ Adds: Simple greedy logic
    │
    └─ YourAlgorithm (your_file.py)
        └─ Adds: Your implementation
```

## Data Flow

```
┌─────────────────────────────────────────────┐
│            home.py (SnakeGame)              │
│  ┌────────────────────────────────────┐    │
│  │  Core Game State & Methods         │    │
│  │  • head position & direction       │    │
│  │  • food position                   │    │
│  │  • segments list                   │    │
│  │  • score tracking                  │    │
│  │                                     │    │
│  │  Reusable Methods:                 │    │
│  │  • move(), move_body()             │    │
│  │  • is_collision(), check_collision│    │
│  │  • turn_right(), turn_left()       │    │
│  │  • get_next_position()             │    │
│  │  • add_segment(), spawn_food()     │    │
│  └────────────────────────────────────┘    │
└─────────────────────────────────────────────┘
              ▲         ▲         ▲
              │         │         │
    ┌─────────┴───┐  ┌──┴──┐  ┌───┴────────┐
    │             │  │     │  │            │
┌───▼──┐    ┌────▼──┐ ┌───▼──┐ ┌──▼────┐  
│ DQN  │    │ A*    │ │Greedy│ │ Your  │
│      │    │       │ │      │ │ Algo  │
└──────┘    └───────┘ └──────┘ └───────┘
   │            │         │         │
   │            │         │         │
   └────────────┴─────────┴─────────┘
                  │
         All use same base!
         No code duplication!
```

## Method Usage Example

```python
# Your algorithm only needs to implement:

class MySnake(SnakeGame):
    def choose_action(self):
        # Use inherited methods:
        next_pos = self.get_next_position("right")  # from SnakeGame
        if not self.is_collision(next_pos):         # from SnakeGame
            self.set_direction("right")              # from SnakeGame
    
    def run_algorithm(self):
        while not self.game_over:
            self.choose_action()                     # your logic
            
            if self.head.distance(self.food) < 20:   # from SnakeGame
                self.add_segment()                   # from SnakeGame
                self.spawn_food()                    # from SnakeGame
            
            self.move_body()                         # from SnakeGame
            self.move()                              # from SnakeGame
            
            if self.check_collision():               # from SnakeGame
                self.game_over = True
```

## Key Benefits

1. **Single Source of Truth**: All game logic in `home.py`
2. **No Duplication**: Algorithms only implement decision logic
3. **Easy Comparison**: All use same game mechanics
4. **Consistent Testing**: Fair comparison between algorithms
5. **Easy Maintenance**: Fix bugs in one place
6. **Rapid Development**: Copy template, implement `choose_action()`

## Adding a New Algorithm

1. Copy `algorithm_template.py` → `my_algorithm.py`
2. Implement `choose_action()` method
3. Run `python my_algorithm.py`
4. (Optional) Add to `compare_algorithms.py`

That's it! No need to touch game mechanics!
