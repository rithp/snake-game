"""
Algorithm Performance Comparison Tool
Compare different snake AI algorithms side-by-side
"""

import time
import sys


def run_comparison():
    """Run and compare different algorithms"""
    
    print("=" * 60)
    print("SNAKE GAME - ALGORITHM COMPARISON")
    print("=" * 60)
    print()
    print("Available Algorithms:")
    print("  1. Manual Play (Human)")
    print("  2. Greedy Algorithm (Simple)")
    print("  3. A* Pathfinding")
    print("  4. Deep Q-Learning (DQN) - Trained Agent")
    print("  5. Deep Q-Learning (DQN) - Train New Agent")
    print()
    
    choice = input("Select algorithm (1-5): ").strip()
    
    if choice == "1":
        print("\nStarting Manual Play...")
        print("Controls: WASD or Arrow Keys")
        time.sleep(1)
        from home import SnakeGame
        game = SnakeGame()
        game.run()
    
    elif choice == "2":
        print("\nStarting Greedy Algorithm...")
        print("The snake will simply move toward the food")
        time.sleep(1)
        from algorithm_template import SnakeGameAlgorithm
        game = SnakeGameAlgorithm(delay=0.1)
        game.run_algorithm()
    
    elif choice == "3":
        print("\nStarting A* Pathfinding Algorithm...")
        print("The snake uses A* to find optimal path to food")
        time.sleep(1)
        from astar_algorithm import SnakeGameAStar
        game = SnakeGameAStar(delay=0.1)
        game.run_algorithm()
    
    elif choice == "4":
        print("\nStarting Deep Q-Learning Agent...")
        try:
            from reinforcement import play_with_agent
            play_with_agent("snake_dqn_final.pth")
        except FileNotFoundError:
            print("Error: No trained model found!")
            print("Please train a model first using option 5")
            print("Or run: python reinforcement.py")
    
    elif choice == "5":
        print("\nStarting DQN Training...")
        print("This will take 10-30 minutes...")
        render_choice = input("Render training? (y/n, slower if yes): ").strip().lower()
        render = render_choice == 'y'
        
        episodes = input("Number of episodes (default 500): ").strip()
        episodes = int(episodes) if episodes.isdigit() else 500
        
        from reinforcement import train
        train(episodes=episodes, render=render)
    
    else:
        print("Invalid choice!")
        return


def benchmark_algorithms():
    """
    Run each algorithm multiple times and collect statistics
    (Non-visual mode for fair comparison)
    """
    print("\n" + "=" * 60)
    print("BENCHMARK MODE - Running algorithms without rendering")
    print("=" * 60)
    
    results = {}
    
    # Add benchmarking logic here if needed
    # This would run each algorithm headless and collect scores
    
    print("\nBenchmark feature coming soon!")
    print("For now, run each algorithm manually to compare")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        benchmark_algorithms()
    else:
        run_comparison()
