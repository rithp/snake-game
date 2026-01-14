"""
Simple Snake Game Prototype using Turtle

"""

import turtle
import time
import random


class SnakeGame:
    def __init__(self):
        # Screen setup
        self.window = turtle.Screen()
        self.window.title("Snake Game - Prototype")
        self.window.bgcolor("black")
        self.window.setup(width=600, height=600)
        self.window.tracer(0)  # Turns off screen updates for manual control
        
        # Snake head
        self.head = turtle.Turtle()
        self.head.speed(0)
        self.head.shape("square")
        self.head.color("lime")
        self.head.penup()
        self.head.goto(0, 0)
        self.head.direction = "stop"
        
        # Snake body
        self.segments = []
        
        # Food
        self.food = turtle.Turtle()
        self.food.speed(0)
        self.food.shape("circle")
        self.food.color("red")
        self.food.penup()
        self.food.goto(0, 100)
        
        # Score
        self.score = 0
        self.high_score = 0
        
        # Score display
        self.pen = turtle.Turtle()
        self.pen.speed(0)
        self.pen.shape("square")
        self.pen.color("white")
        self.pen.penup()
        self.pen.hideturtle()
        self.pen.goto(0, 260)
        self.update_score()
        
        # Game settings
        self.delay = 0.1
        
        # Keyboard bindings
        self.window.listen()
        self.window.onkeypress(self.go_up, "w")
        self.window.onkeypress(self.go_down, "s")
        self.window.onkeypress(self.go_left, "a")
        self.window.onkeypress(self.go_right, "d")
        self.window.onkeypress(self.go_up, "Up")
        self.window.onkeypress(self.go_down, "Down")
        self.window.onkeypress(self.go_left, "Left")
        self.window.onkeypress(self.go_right, "Right")
    
    def update_score(self):
        """Update score display"""
        self.pen.clear()
        self.pen.write(f"Score: {self.score}  High Score: {self.high_score}", 
                      align="center", font=("Courier", 24, "normal"))
    
    def go_up(self):
        if self.head.direction != "down":
            self.head.direction = "up"
    
    def go_down(self):
        if self.head.direction != "up":
            self.head.direction = "down"
    
    def go_left(self):
        if self.head.direction != "right":
            self.head.direction = "left"
    
    def go_right(self):
        if self.head.direction != "left":
            self.head.direction = "right"
    
    def set_direction(self, direction):
        """Set direction with validation to prevent 180-degree turns"""
        if direction == "up" and self.head.direction != "down":
            self.head.direction = "up"
        elif direction == "down" and self.head.direction != "up":
            self.head.direction = "down"
        elif direction == "left" and self.head.direction != "right":
            self.head.direction = "left"
        elif direction == "right" and self.head.direction != "left":
            self.head.direction = "right"
    
    def turn_right(self, direction=None):
        """Turn right from current or given direction"""
        current = direction if direction else self.head.direction
        directions = ["up", "right", "down", "left"]
        idx = directions.index(current) if current in directions else 0
        new_direction = directions[(idx + 1) % 4]
        if not direction:  # Apply to head if no direction given
            self.set_direction(new_direction)
        return new_direction
    
    def turn_left(self, direction=None):
        """Turn left from current or given direction"""
        current = direction if direction else self.head.direction
        directions = ["up", "right", "down", "left"]
        idx = directions.index(current) if current in directions else 0
        new_direction = directions[(idx - 1) % 4]
        if not direction:  # Apply to head if no direction given
            self.set_direction(new_direction)
        return new_direction
    
    def get_next_position(self, direction=None):
        """Get the next position based on current or given direction"""
        current = direction if direction else self.head.direction
        x = self.head.xcor()
        y = self.head.ycor()
        
        if current == "up":
            y += 20
        elif current == "down":
            y -= 20
        elif current == "left":
            x -= 20
        elif current == "right":
            x += 20
        
        return (x, y)
    
    def is_collision(self, position=None):
        """Check if a position would cause collision (or current head position if None)"""
        if position:
            x, y = position
        else:
            x = self.head.xcor()
            y = self.head.ycor()
        
        # Wall collision
        if abs(x) > 290 or abs(y) > 290:
            return True
        
        # Self collision
        for segment in self.segments:
            if abs(segment.xcor() - x) < 20 and abs(segment.ycor() - y) < 20:
                return True
        
        return False
    
    def add_segment(self):
        """Add a new segment to the snake"""
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        self.segments.append(new_segment)
    
    def move_body(self):
        """Move the body segments to follow the head"""
        # Move the end segments first in reverse order
        for index in range(len(self.segments) - 1, 0, -1):
            x = self.segments[index - 1].xcor()
            y = self.segments[index - 1].ycor()
            self.segments[index].goto(x, y)
        
        # Move segment 0 to where the head is
        if len(self.segments) > 0:
            x = self.head.xcor()
            y = self.head.ycor()
            self.segments[0].goto(x, y)
    
    def move(self):
        """Move the snake based on current direction"""
        if self.head.direction == "up":
            y = self.head.ycor()
            self.head.sety(y + 20)
        
        if self.head.direction == "down":
            y = self.head.ycor()
            self.head.sety(y - 20)
        
        if self.head.direction == "left":
            x = self.head.xcor()
            self.head.setx(x - 20)
        
        if self.head.direction == "right":
            x = self.head.xcor()
            self.head.setx(x + 20)
    
    def check_collision(self):
        """Check for wall and self collision"""
        return self.is_collision()
    
    def reset_game(self):
        """Reset game after collision"""
        time.sleep(1)
        self.head.goto(0, 0)
        self.head.direction = "stop"
        
        # Hide segments
        for segment in self.segments:
            segment.goto(1000, 1000)
        
        self.segments.clear()
        
        # Reset score
        self.score = 0
        self.delay = 0.1
        self.update_score()
    
    def spawn_food(self):
        """Spawn food at random location"""
        x = random.randint(-270, 270)
        y = random.randint(-270, 270)
        # Snap to grid
        x = (x // 20) * 20
        y = (y // 20) * 20
        self.food.goto(x, y)
    
    def run(self):
        """Main game loop"""
        while True:
            self.window.update()
            
            # Check collision with food
            if self.head.distance(self.food) < 20:
                # Move food to random spot
                self.spawn_food()
                
                # Add a segment
                self.add_segment()
                
                # Increase score
                self.score += 10
                
                # Decrease delay (increase speed)
                if self.delay > 0.001:
                    self.delay -= 0.001
                
                if self.score > self.high_score:
                    self.high_score = self.score
                
                self.update_score()
            
            # Move body segments
            self.move_body()
            
            # Move head
            self.move()
            
            # Check for collision
            if self.check_collision():
                self.reset_game()
            
            time.sleep(self.delay)


# For manual play
if __name__ == "__main__":
    game = SnakeGame()
    game.run()
