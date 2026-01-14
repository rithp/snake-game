"""
Deep Q-Learning Reinforcement Learning Agent for Snake Game
Uses DQN (Deep Q-Network) to learn how to play the snake game
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import random
from collections import deque
import turtle
import time
from home import SnakeGame


class DQN(nn.Module):
    """Deep Q-Network neural network"""
    def __init__(self, input_size, hidden_size, output_size):
        super(DQN, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)
        return x


class SnakeGameRL(SnakeGame):
    """Extended Snake Game for RL training"""
    def __init__(self, render=True):
        if render:
            super().__init__()
        else:
            # Minimal setup for faster training without rendering
            self.window = turtle.Screen()
            self.window.tracer(0)
            self.window.setup(width=600, height=600)
            
            self.head = turtle.Turtle()
            self.head.penup()
            self.head.goto(0, 0)
            self.head.direction = "stop"
            
            self.food = turtle.Turtle()
            self.food.penup()
            self.food.goto(0, 100)
            
            self.segments = []
            self.score = 0
            self.high_score = 0
            self.delay = 0.01  # Faster for training
            
            # Dummy pen for non-rendering mode
            self.pen = turtle.Turtle()
            self.pen.hideturtle()
        
        self.render = render
        self.done = False
        self.steps = 0
        self.max_steps = 1000
    
    def get_state(self):
        """
        Get current game state as numpy array
        Returns 11 values:
        - Danger straight, right, left
        - Current direction (4 values: up, down, left, right)
        - Food location relative to head (4 values: up, down, left, right)
        """
        head_x = self.head.xcor()
        head_y = self.head.ycor()
        
        # Current direction
        dir_up = self.head.direction == "up"
        dir_down = self.head.direction == "down"
        dir_left = self.head.direction == "left"
        dir_right = self.head.direction == "right"
        
        # Check danger in different directions (using parent methods)
        danger_straight = self.is_collision(self.get_next_position(self.head.direction))
        danger_right = self.is_collision(self.get_next_position(self.turn_right(self.head.direction)))
        danger_left = self.is_collision(self.get_next_position(self.turn_left(self.head.direction)))
        
        # Food location relative to snake head
        food_x = self.food.xcor()
        food_y = self.food.ycor()
        
        food_up = food_y > head_y
        food_down = food_y < head_y
        food_left = food_x < head_x
        food_right = food_x > head_x
        
        state = [
            danger_straight,
            danger_right,
            danger_left,
            
            dir_up,
            dir_down,
            dir_left,
            dir_right,
            
            food_up,
            food_down,
            food_left,
            food_right
        ]
        
        return np.array(state, dtype=int)
    
    def step(self, action):
        """
        Take an action and return (state, reward, done)
        Actions: 0 = straight, 1 = right, 2 = left
        """
        self.steps += 1
        
        # Convert action to direction using parent methods
        if action == 1:  # Turn right
            self.turn_right()
        elif action == 2:  # Turn left
            self.turn_left()
        # action == 0 means continue straight (no change)
        
        # If snake hasn't started moving yet, start moving up
        if self.head.direction == "stop":
            self.head.direction = "up"
        
        # Store old distance to food
        old_distance = self.head.distance(self.food)
        
        # Move the snake using parent methods
        self.move_body()
        self.move()
        
        # Calculate reward
        reward = 0
        
        # Check collision
        if self.check_collision() or self.steps > self.max_steps:
            self.done = True
            reward = -10
            return self.get_state(), reward, self.done
        
        # Check if ate food
        if self.head.distance(self.food) < 20:
            reward = 10
            self.spawn_food()
            
            # Add segment using parent method
            self.add_segment()
            
            self.score += 10
            if self.score > self.high_score:
                self.high_score = self.score
            
            # Reset step counter to allow more exploration
            self.steps = max(0, self.steps - 100)
        else:
            # Small reward for moving closer to food
            new_distance = self.head.distance(self.food)
            if new_distance < old_distance:
                reward = 0.1
            else:
                reward = -0.1
        
        if self.render:
            self.window.update()
            self.update_score()
        
        return self.get_state(), reward, self.done
    
    def reset(self):
        """Reset the game to initial state"""
        self.head.goto(0, 0)
        self.head.direction = "stop"
        
        for segment in self.segments:
            segment.goto(1000, 1000)
        self.segments.clear()
        
        self.score = 0
        self.done = False
        self.steps = 0
        self.spawn_food()
        
        if self.render:
            self.update_score()
        
        return self.get_state()


class DQNAgent:
    """Deep Q-Learning Agent"""
    def __init__(self, state_size=11, action_size=3, hidden_size=256):
        self.state_size = state_size
        self.action_size = action_size
        self.memory = deque(maxlen=100000)
        
        # Hyperparameters
        self.gamma = 0.95  # Discount factor
        self.epsilon = 1.0  # Exploration rate
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995
        self.learning_rate = 0.001
        self.batch_size = 64
        
        # Neural networks
        self.model = DQN(state_size, hidden_size, action_size)
        self.target_model = DQN(state_size, hidden_size, action_size)
        self.optimizer = optim.Adam(self.model.parameters(), lr=self.learning_rate)
        self.criterion = nn.MSELoss()
        
        self.update_target_model()
    
    def update_target_model(self):
        """Copy weights from model to target_model"""
        self.target_model.load_state_dict(self.model.state_dict())
    
    def remember(self, state, action, reward, next_state, done):
        """Store experience in memory"""
        self.memory.append((state, action, reward, next_state, done))
    
    def act(self, state):
        """Choose action using epsilon-greedy policy"""
        if np.random.random() <= self.epsilon:
            return random.randrange(self.action_size)
        
        state_tensor = torch.FloatTensor(state).unsqueeze(0)
        with torch.no_grad():
            q_values = self.model(state_tensor)
        return torch.argmax(q_values).item()
    
    def replay(self):
        """Train the model using experience replay"""
        if len(self.memory) < self.batch_size:
            return
        
        # Sample random minibatch
        minibatch = random.sample(self.memory, self.batch_size)
        
        states = torch.FloatTensor([experience[0] for experience in minibatch])
        actions = torch.LongTensor([experience[1] for experience in minibatch])
        rewards = torch.FloatTensor([experience[2] for experience in minibatch])
        next_states = torch.FloatTensor([experience[3] for experience in minibatch])
        dones = torch.FloatTensor([experience[4] for experience in minibatch])
        
        # Current Q values
        current_q_values = self.model(states).gather(1, actions.unsqueeze(1))
        
        # Next Q values from target network
        with torch.no_grad():
            next_q_values = self.target_model(next_states).max(1)[0]
            target_q_values = rewards + (1 - dones) * self.gamma * next_q_values
        
        # Compute loss
        loss = self.criterion(current_q_values.squeeze(), target_q_values)
        
        # Optimize
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
        
        # Decay epsilon
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay
    
    def save(self, filename):
        """Save model weights"""
        torch.save({
            'model_state_dict': self.model.state_dict(),
            'optimizer_state_dict': self.optimizer.state_dict(),
            'epsilon': self.epsilon
        }, filename)
    
    def load(self, filename):
        """Load model weights"""
        checkpoint = torch.load(filename)
        self.model.load_state_dict(checkpoint['model_state_dict'])
        self.optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
        self.epsilon = checkpoint['epsilon']
        self.update_target_model()


def train(episodes=1000, render=False):
    """Train the DQN agent"""
    game = SnakeGameRL(render=render)
    agent = DQNAgent()
    
    scores = []
    avg_scores = []
    
    for episode in range(episodes):
        state = game.reset()
        total_reward = 0
        
        while not game.done:
            action = agent.act(state)
            next_state, reward, done = game.step(action)
            
            agent.remember(state, action, reward, next_state, done)
            agent.replay()
            
            state = next_state
            total_reward += reward
        
        scores.append(game.score)
        avg_score = np.mean(scores[-100:]) if len(scores) >= 100 else np.mean(scores)
        avg_scores.append(avg_score)
        
        # Update target network every 10 episodes
        if episode % 10 == 0:
            agent.update_target_model()
        
        # Print progress
        print(f"Episode: {episode}/{episodes}, Score: {game.score}, "
              f"Avg Score: {avg_score:.2f}, Epsilon: {agent.epsilon:.3f}, "
              f"High Score: {game.high_score}")
        
        # Save model periodically
        if episode % 100 == 0 and episode > 0:
            agent.save(f"snake_dqn_episode_{episode}.pth")
            print(f"Model saved at episode {episode}")
    
    # Save final model
    agent.save("snake_dqn_final.pth")
    print("Training completed! Final model saved.")
    
    return agent, scores, avg_scores


def play_with_agent(model_path="snake_dqn_final.pth"):
    """Play the game using trained agent"""
    game = SnakeGameRL(render=True)
    agent = DQNAgent()
    agent.load(model_path)
    agent.epsilon = 0  # No exploration, only exploitation
    
    state = game.reset()
    
    while True:
        action = agent.act(state)
        next_state, reward, done = game.step(action)
        
        state = next_state
        
        if done:
            print(f"Game Over! Score: {game.score}")
            time.sleep(2)
            state = game.reset()
        
        time.sleep(0.05)  # Slow down for visibility


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "play":
        # Play with trained model
        model_file = sys.argv[2] if len(sys.argv) > 2 else "snake_dqn_final.pth"
        print(f"Playing with model: {model_file}")
        play_with_agent(model_file)
    else:
        # Train the agent
        print("Starting training...")
        print("Use 'python reinforcement.py play' to watch the trained agent")
        print("Use 'python reinforcement.py play <model_file>' to use specific model")
        
        # Train with rendering off for faster training
        # Change render=True to watch training in real-time (slower)
        train(episodes=500, render=False)
