# Artificial Intelligence Search Algorithms Project

This project is a university Artificial Intelligence assignment that demonstrates classic graph search algorithms. The program loads a state-space graph from a text file, then searches from a configurable initial state to a configurable goal state.

## Implemented Algorithms

Uninformed search:

1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Uniform Cost Search (UCS)
4. Depth-Limited Search (DLS)
5. Iterative Deepening Depth-First Search (IDDFS)

Informed search:

6. Greedy Best-First Search
7. A* Search

## How To Run

Run from the project root:

```bash
python src/main.py
```

You can also run non-interactively:

```bash
python src/main.py data_test/graph_simple1.txt 1
python src/main.py data_test/graph_simple2.txt 3
python src/main.py data_test/graph_iran_cities.txt 7
```

Override the start or goal state:

```bash
python src/main.py data_test/graph_usa_cities.txt 7 --start NewYork --goal LosAngeles
```

Set depth limits:

```bash
python src/main.py data_test/graph_simple2.txt 4 --depth-limit 2
python src/main.py data_test/graph_iran_cities.txt 5 --max-depth 6
```

## Data File Format

Each graph file uses this format:

```text
InitialState GoalState
State1 State2 Cost
State2 State3 Cost
SLD
State1 GoalState HeuristicValue
State2 GoalState HeuristicValue
GoalState GoalState 0
```

The first line defines the default initial and goal states. Lines before `SLD` define undirected weighted graph edges. Lines after `SLD` define heuristic values used by Greedy Best-First Search and A* Search.

Example:

```text
A C
A B 5
B C 2
A C 10
SLD
A C 8
B C 2
C C 0
```

## Example Output

```text
Running: A* Search

===== Step 1 =====
Selected node: A
Depth: 0
Path cost: 0
g(n): 0
h(n): 8.0
f(n) = g(n) + h(n): 8.0
Generated child nodes: [B(g=5.0, h=2.0, f=7.0), C(g=10.0, h=0, f=10.0)]
Current frontier: [B(g=5.0, h=2.0, f=7.0), C(g=10.0, h=0, f=10.0)]
Explored/expanded nodes: ['A']
```

At the end, the program prints the final path, total path cost, expanded node count, and generated child node count.
