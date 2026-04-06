import gymnasium as gym
from finance_env import FinanceEnv

env = FinanceEnv()
state, _ = env.reset()

for _ in range(10):
    action = env.action_space.sample()  # random baseline
    state, reward, done, _, _ = env.step(action)
    print(f"Step reward: {reward:.2f}, State: {state}")
    if done:
        break
