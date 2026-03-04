# Pac-Man Multi-Agent AI

This project extends the classic Pac-Man environment to a **multi-agent setting**, where both Pac-Man and the ghosts act as agents making decisions within a game tree.

The goal of the project is to implement and analyze **adversarial search algorithms**, focusing on **Minimax** and **Alpha-Beta Pruning**.


# Implemented Agents

## Reflex Agent
A rule-based agent that selects actions using an evaluation function.

The evaluation function considers:
- distance to food
- distance to ghosts
- scared ghost timers
- current game score

Key ideas used in the evaluation:
- reward actions that **move Pac-Man closer to food**
- penalize proximity to **active ghosts**
- reward chasing **scared ghosts**
- penalize the **STOP action**
- incorporate the **game score** into the final evaluation

Distances are computed using **Manhattan distance**, which fits the grid-based movement of Pac-Man.


# Adversarial Search Algorithms

## Minimax

Implements the classical **Minimax algorithm** for adversarial decision making.

Game roles:
- **Pac-Man (Max agent)** → tries to maximize the score
- **Ghosts (Min agents)** → try to minimize Pac-Man's score

The algorithm recursively explores the game tree using:

- `getLegalActions(agentIndex)`
- `generateSuccessor(agentIndex, action)`
- `getNumAgents()`
- `isWin()` / `isLose()`

The tree alternates between:
- **Max nodes (Pac-Man)**
- **Min nodes (Ghosts)**

The best action for Pac-Man is selected based on the highest returned Minimax value.


## Alpha-Beta Pruning

An optimized version of Minimax that **reduces the number of evaluated nodes** by pruning branches that cannot affect the final decision.

Two bounds are used:

- **α (alpha)** → best value for the maximizing player
- **β (beta)** → best value for the minimizing player

Pruning occurs when:

```
value ≥ β   (for Max nodes)
value ≤ α   (for Min nodes)
```

Key benefits:
- significantly **reduces search space**
- produces the **same optimal decision as Minimax**
- improves performance for deeper searches


# Technologies Used

- **Python**
- Game tree search algorithms
- Adversarial search
- Manhattan distance heuristic
- Recursive search strategies

- Optimization using **Alpha-Beta pruning**
- Designing **evaluation functions for game agents**
- Handling **multi-agent environments**
