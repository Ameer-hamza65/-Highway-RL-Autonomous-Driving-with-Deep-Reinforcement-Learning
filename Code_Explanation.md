# Highway-RL Agent: Code & Implementation Strategy

## 1. Project Overview
This document explains the architecture, working mechanism, and implementation strategy of the Reinforcement Learning (RL) agent designed to navigate the `highway-fast-v0` environment. 

The primary objective of this project was to implement a Proximal Policy Optimization (PPO) algorithm that learns to drive a simulated vehicle at high speeds without crashing, navigating through traffic safely.

---

## 2. Core Implementation Strategy
To solve this environment successfully within standard computing limits (CPU-only), we adopted a highly focused implementation strategy based on **Reward Shaping** and **Algorithm Tuning**.

### A. The Algorithm (PPO)
We chose **Proximal Policy Optimization (PPO)** because it is the industry standard for continuous and discrete control tasks. It strikes the perfect balance between sample efficiency (learning quickly) and stability (not forgetting what it learned).

### B. Reward Shaping (The Secret Sauce)
Out of the box, the `highway-fast-v0` environment gives confusing rewards. Our strategy involved creating a custom "Wrapper" around the environment (`environment.py`) to fundamentally change how the AI is rewarded:
1. **High-Speed Incentive:** The AI gets maximum points linearly based on how fast it drives.
2. **Crash Penalty:** The AI receives a massive negative reward (-5) if it crashes, instantly ending the episode.
3. **Discount Factor (Gamma = 0.8):** We lowered the discount factor to make the AI focus on short-term rewards rather than infinite survival. This resulted in an aggressive driving policy where the car learns to weave through traffic at top speed.

---

## 3. How the Code Works (File by File)

The repository is modularly designed, following professional software engineering practices. Here is how the pieces fit together:

### `src/config.py` (The Brain's Settings)
This file holds every single hyperparameter and setting. By centralizing the configuration here, we ensure that the neural network size, the number of vehicles on the road (15), and the learning rate are completely separated from the core logic.

### `src/environment.py` (The Simulator)
This is where the simulation happens. 
- It loads the `highway-fast-v0` environment.
- It applies our `CustomRewardWrapper`, intercepting the default game score and injecting our custom High-Speed/Crash-Penalty logic.
- It configures the "Observation Space" to be a flattened matrix so the neural network can easily process the positions of surrounding cars.

### `src/model.py` (The Neural Network)
This file handles the creation of the AI. It initializes the PPO agent from the `stable-baselines3` library. It sets up the neural network architecture (a Multi-Layer Perceptron) with 2 layers of 256 neurons each (`net_arch=[256, 256]`).

### `src/train.py` (The Teacher)
This script runs the learning loop. 
- It creates 8 parallel environments (`make_vec_env`) so the AI can play 8 games simultaneously on your CPU, drastically speeding up learning.
- It trains the agent for 150,000 timesteps.
- It automatically saves "checkpoints" at the start, middle, and end of training.

### `src/evaluate.py` (The Tester)
Once training is complete, this script is used to test the agent. 
- It loads the pre-trained `.zip` model.
- It places the trained agent back into the environment to play the game live.
- It captures the game frame-by-frame and stitches those frames together to create `.mp4` videos and the final `evolution.gif`.

---

## 4. Execution Flow
Below is a clear visual flowchart of how the system operates:

![Architecture Diagram](architecture.png)

If you want to trace the data through the system, the flow is as follows:
1. `train.py` calls `config.py` to get settings.
2. `train.py` calls `environment.py` to build the world.
3. `train.py` calls `model.py` to spawn the brain.
4. The Brain plays the game 150,000 times, updating its neural weights every 512 steps.
5. The final brain is saved as `fully_trained.zip`.
6. `evaluate.py` is run to visually demonstrate what the brain learned.
