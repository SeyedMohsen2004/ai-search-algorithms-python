import argparse
import os

from problem import GraphProblem
from search import Search


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DEFAULT_FILE = os.path.join(PROJECT_ROOT, "data_test", "graph_simple1.txt")
DEFAULT_DEPTH_LIMIT = 3
DEFAULT_MAX_DEPTH = 3


def load_graph_problem(filename, initial_override=None, goal_override=None):
    """Load a graph file from data_test format."""
    with open(filename, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]

    if not lines:
        raise ValueError("File is empty")

    first_line = lines[0].split()
    if len(first_line) < 2:
        raise ValueError("First line must contain initial and goal states")

    initial = initial_override or first_line[0]
    goal = goal_override or first_line[1]
    graph = {}
    heuristics = {}
    reading_heuristics = False

    for line in lines[1:]:
        if line.upper() == "SLD":
            reading_heuristics = True
            continue

        parts = line.split()
        if len(parts) < 3:
            continue

        state1, state2, value = parts[0], parts[1], float(parts[2])

        if reading_heuristics:
            heuristics.setdefault(state1, {})[state2] = value
            heuristics.setdefault(state2, {})[state1] = value
        else:
            graph.setdefault(state1, {})[state2] = value
            graph.setdefault(state2, {})[state1] = value

    return GraphProblem(initial, goal, graph, heuristics)


def choose_algorithm(choice, depth_limit, max_depth):
    methods = {
        "1": ("BFS", Search.breadth_first_search),
        "2": ("DFS", Search.depth_first_search),
        "3": ("UCS", Search.uniform_cost_search),
        "4": ("DLS", lambda problem: Search.depth_limited_search(problem, depth_limit)),
        "5": ("IDDFS", lambda problem: Search.iterative_deepening_search(problem, max_depth)),
        "6": ("Greedy Best-First Search", Search.greedy_search),
        "7": ("A* Search", Search.astar_search),
    }
    return methods.get(choice)


def print_menu():
    print("\nAvailable algorithms:")
    print("1. Breadth-First Search (BFS)")
    print("2. Depth-First Search (DFS)")
    print("3. Uniform Cost Search (UCS)")
    print("4. Depth-Limited Search (DLS)")
    print("5. Iterative Deepening DFS (IDDFS)")
    print("6. Greedy Best-First Search")
    print("7. A* Search")


def ask_for_limit(prompt, default_value):
    user_input = input(prompt).strip()
    try:
        if not user_input:
            raise ValueError
        limit = int(user_input)
        if limit < 0:
            raise ValueError
        return limit
    except ValueError:
        print(f"Invalid or empty input. Using default value: {default_value}")
        return default_value


def parse_arguments():
    parser = argparse.ArgumentParser(description="AI search algorithms project")
    parser.add_argument("file", nargs="?", help="Path to a graph file inside data_test")
    parser.add_argument("algorithm", nargs="?", help="Algorithm number from 1 to 7")
    parser.add_argument("--start", help="Override the initial state from the file")
    parser.add_argument("--goal", help="Override the goal state from the file")
    parser.add_argument("--depth-limit", type=int, default=DEFAULT_DEPTH_LIMIT, help="Depth limit for DLS")
    parser.add_argument("--max-depth", type=int, default=DEFAULT_MAX_DEPTH, help="Maximum depth for IDDFS")
    return parser.parse_args()


def main():
    args = parse_arguments()

    print("=" * 60)
    print("       AI Search Algorithms Project")
    print("=" * 60)

    file_path = args.file
    if not file_path:
        file_path = input("Enter graph data file path (press Enter for sample): ").strip()

    if not file_path:
        file_path = DEFAULT_FILE

    if not os.path.isabs(file_path):
        file_path = os.path.abspath(file_path)

    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        print(f"Using sample data instead: {DEFAULT_FILE}")
        file_path = DEFAULT_FILE

    problem = load_graph_problem(file_path, args.start, args.goal)
    print(f"\nLoaded file: {file_path}")
    print(f"Problem: {problem}")

    algorithm_choice = args.algorithm
    if not algorithm_choice:
        print_menu()
        algorithm_choice = input("Choice (1-7): ").strip()
        if algorithm_choice == "4":
            args.depth_limit = ask_for_limit("Enter depth limit: ", DEFAULT_DEPTH_LIMIT)
        elif algorithm_choice == "5":
            args.max_depth = ask_for_limit("Enter maximum depth: ", DEFAULT_MAX_DEPTH)

    selected = choose_algorithm(algorithm_choice, args.depth_limit, args.max_depth)
    if not selected:
        print("Invalid choice")
        return

    algorithm_name, algorithm = selected
    print(f"\nRunning: {algorithm_name}")
    result = algorithm(problem)

    if result:
        print("\n" + "=" * 60)
        print("Search successful")
        print("Path:", " -> ".join(str(node.state) for node in result.path()))
        print("Total cost:", result.path_cost)
        print("Expanded nodes:", result.expanded_count)
        print("Generated child nodes:", result.generated_count)
        print("=" * 60)
    else:
        print("\nSearch failed")


if __name__ == "__main__":
    main()
