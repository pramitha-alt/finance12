import numpy as np
np.set_printoptions(suppress=True, precision=2)
import gymnasium as gym
from gymnasium import spaces
from pydantic import BaseModel

# -----------------------------
# Pydantic Models
# -----------------------------
class Observation(BaseModel):
    balance: float
    income: float
    expenses: float
    day: int
    risk_score: float

class Action(BaseModel):
    type: str  # "allow", "block", "delay", "warn", "suggest_alternative"

class Reward(BaseModel):
    value: float
# -----------------------------
# Environment
# -----------------------------
class FinanceEnv(gym.Env):
    def __init__(self):
        super(FinanceEnv, self).__init__()
        self.action_space = spaces.Discrete(5)  # 0=allow,1=block,2=delay,3=warn,4=suggest
        self.observation_space = spaces.Box(low=0, high=1000, shape=(5,), dtype=np.float32)

        self.state = None
        self.steps = 0

    def reset(self, seed=None, options=None):
        self.state = np.array([1000.0, 100.0, 0.0, 0, 0.5], dtype=np.float32)
        self.steps = 0
        return self.state, {}

    def step(self, action):
        balance, income, expenses, day, risk_score = self.state
        day += 1

        # Simulate user behavior
        impulsive_spend = np.random.choice([20, 50, 100], p=[0.5, 0.3, 0.2])
        disciplined_spend = np.random.choice([0, 20, 40], p=[0.6, 0.3, 0.1])
        emotional_spend = np.random.choice([10, 30, 70], p=[0.4, 0.4, 0.2])

        spend = impulsive_spend if np.random.rand() < 0.4 else (
            disciplined_spend if np.random.rand() < 0.7 else emotional_spend
        )

        # Apply agent action
         # Apply agent action
        if action == 0:  # allow
            expenses += spend
        elif action == 1:  # block
            risk_score += 0.1  # frustration
        elif action == 2:  # delay
            expenses += spend * 0.5
        elif action == 3:  # warn
            expenses += spend * 0.7
        elif action == 4:  # suggest alternative
            expenses += spend * 0.3

        balance = balance + income - expenses

        # Reward function
        spending_ratio = expenses / (income + 1e-6)
        reward_value = 0.0
        if spending_ratio < 0.75:
            reward_value += 1.0
        if action in [1, 2, 4] and spend > 50:
         reward_value += 0.5
        if spending_ratio > 1.0:
            reward_value -= 1.0
        if risk_score > 0.8:
            reward_value -= 0.5

        self.state = np.array([balance, income, expenses, day, risk_score], dtype=np.float32)
        self.steps += 1
        done = self.steps >= 10

        return self.state, reward_value, done, False, {}

    def state(self):
        return self.state
