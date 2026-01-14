"""
Template for implementing different algorithms for Snake Game
Copy this file and implement your algorithm in the choose_action() method
"""

import time
from home import SnakeGame


class SnakeGameAlgorithm(SnakeGame):
    """
    Base class for algorithm-controlled Snake game
    Inherit from this to implement different algorithms (A*, BFS, Genetic, etc.)
    """
    
    def __init__(self, delay=0.05):
        super().__init__()
        self.delay = delay
        self.game_over = False
    
    def choose_action(self):
        """
        IMPLEMENT THIS METHOD with your algorithm
        
        Available information:
        - self.head.xcor(), self.head.ycor() - head position
        - self.head.direction - current direction ("up", "down", "left", "right", "stop")
        - self.food.xcor(), self.food.ycor() - food position
        - self.segments - list of body segments
        - self.score - current score
        
        Available helper methods from SnakeGame:
        - self.get_next_position(direction) - returns (x, y) for next position
        - self.is_collision(position) - returns True if position causes collision
        - self.turn_right(direction) - returns direction after turning right
        - self.turn_left(direction) - returns direction after turning left
        - self.set_direction(direction) - set head direction with validation
        
        Return: None (just set the direction using set_direction or go_up/down/left/right)
        """
        # Example: Simple greedy algorithm (move toward food)
        head_x = self.head.xcor()
        head_y = self.head.ycor()
        food_x = self.food.xcor()
        food_y = self.food.ycor()
        
        # Prefer horizontal movement if further away horizontally
        if abs(food_x - head_x) > abs(food_y - head_y):
            if food_x > head_x:
                self.set_direction("right")
            else:
                self.set_direction("left")
        else:
            if food_y > head_y:
                self.set_direction("up")
            else:
                self.set_direction("down")
    
    def run_algorithm(self):
        """Main game loop with algorithm control"""
        while not self.game_over:
            self.window.update()
            
            # Let algorithm choose next move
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
            
            # Move snake
            self.move_body()
            self.move()
            
            # Check for collision
            if self.check_collision():
                print(f"Game Over! Final Score: {self.score}")
                self.game_over = True
            
            time.sleep(self.delay)


# Example usage
if __name__ == "__main__":
    print("Running Snake with Simple Greedy Algorithm")
    print("The snake will move toward the food")
    game = SnakeGameAlgorithm(delay=0.1)
    game.run_algorithm()
