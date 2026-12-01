---
layout: page
title: search, MDPs and Q-learning
description: Search, MDPs and Q-learning for mazes, Tic-Tac-Toe and Connect 4 (MSc coursework, Python)
img: assets/img/projects/ai_maze.png
importance: 5
category: coursework
---

<p><a href="https://github.com/jjzsilva9/artificial-intelligence">Code</a></p>

Coursework for CS7IS2, the Artificial Intelligence module at Trinity College Dublin: two assignments, each with its own solvers, benchmarks and written report.

## Maze solvers

Four search algorithms (DFS, BFS, and A\* with Manhattan and Euclidean heuristics) and two MDP solvers (value iteration and policy iteration), benchmarked over 1,700 trials on mazes from 10×10 to 50×50, generated with [mazelib](https://github.com/john-science/mazelib).

<div style="position: relative; width: 100%; aspect-ratio: 16 / 9; margin-bottom: 1rem;">
  <iframe src="https://www.youtube-nocookie.com/embed/o1R1HgAzGZY" title="Maze solvers demo" style="position: absolute; inset: 0; width: 100%; height: 100%; border: 0;" allowfullscreen loading="lazy"></iframe>
</div>

- Every algorithm except DFS finds the optimal path at all sizes; both A\* variants explore the fewest states and solve fastest.
- The MDP solvers are far slower and use far more memory, since they compute values for every state, but they produce a policy from every start point.
- Value iteration is more prone to cycles than policy iteration; a high enough discount factor (above 0.95) is the main thing that prevents them.

A\* with the Manhattan heuristic was the best solver overall. [Report (PDF)](https://github.com/jjzsilva9/artificial-intelligence/blob/main/assignment1/report.pdf)

## Agents for Tic-Tac-Toe and Connect 4

Minimax (with alpha-beta pruning, memoization, move ordering and depth limiting) against tabular Q-learning and a Deep Q-Network, built on [PettingZoo](https://pettingzoo.farama.org/).

<div style="position: relative; width: 100%; aspect-ratio: 16 / 9; margin-bottom: 1rem;">
  <iframe src="https://www.youtube-nocookie.com/embed/zw6SiEG0UV8" title="Tic-Tac-Toe and Connect 4 agents demo" style="position: absolute; inset: 0; width: 100%; height: 100%; border: 0;" allowfullscreen loading="lazy"></iframe>
</div>

- Memoization had the biggest single effect on minimax search cost; combined with move ordering and alpha-beta pruning, it cut time per move by 34.5× on Connect 4.
- Shallow minimax lost to deeper opponents through the horizon effect.
- Experience replay appeared to stabilise DQN training, but the choice of opponent (random or self-play) mattered most.

Cross-model tournament, with every agent playing every other agent 100 times as each player:

| Agent                | Win % as P1 | Win % as P2 |
| -------------------- | ----------- | ----------- |
| Minimax (depth 4)    | **84.3**    | **57.6**    |
| Tabular Q-learning   | 79.7        | 28.9        |
| Default              | 60.6        | 32.4        |
| DQN (random, replay) | 34.9        | 41.6        |
| Random               | 17.3        | 3.7         |

Minimax was the strongest agent; among the learning agents, tabular Q-learning did best, suggesting the DQN needed more tuning or training. [Report (PDF)](https://github.com/jjzsilva9/artificial-intelligence/blob/main/assignment2/report.pdf)
