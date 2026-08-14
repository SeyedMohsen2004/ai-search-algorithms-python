import heapq
from collections import deque
from dataclasses import dataclass

from node import Node


@dataclass
class SearchResult:
    """Final node plus the real search statistics."""

    node: Node
    expanded_count: int
    generated_count: int

    def path(self):
        return self.node.path()

    @property
    def path_cost(self):
        return self.node.path_cost


class Search:
    """Textbook implementations of uninformed and informed graph search."""

    @staticmethod
    def _state_list(nodes):
        return [node.state for node in nodes]

    @staticmethod
    def _path_states(node):
        return {path_node.state for path_node in node.path()}

    @staticmethod
    def _format_frontier(frontier_nodes, problem=None, mode=None):
        if not frontier_nodes:
            return "[]"

        entries = []
        for node in frontier_nodes:
            if mode == "greedy":
                entries.append(f"{node.state}(h={problem.heuristic(node.state)})")
            elif mode == "astar":
                h_value = problem.heuristic(node.state)
                f_value = node.path_cost + h_value
                entries.append(
                    f"{node.state}(g={node.path_cost}, h={h_value}, f={f_value})"
                )
            else:
                entries.append(f"{node.state}(cost={node.path_cost}, depth={node.depth})")
        return "[" + ", ".join(entries) + "]"

    @staticmethod
    def _print_step(
        step,
        node,
        generated_children,
        frontier_nodes,
        expanded_states,
        problem=None,
        mode=None,
        message=None,
    ):
        print(f"\n===== Step {step} =====")
        print(f"Selected node: {node.state}")
        print(f"Depth: {node.depth}")
        print(f"Path cost: {node.path_cost}")

        if mode == "greedy":
            print(f"h(n): {problem.heuristic(node.state)}")
        elif mode == "astar":
            h_value = problem.heuristic(node.state)
            print(f"g(n): {node.path_cost}")
            print(f"h(n): {h_value}")
            print(f"f(n) = g(n) + h(n): {node.path_cost + h_value}")

        if generated_children:
            print("Generated child nodes:", Search._format_frontier(generated_children, problem, mode))
        else:
            print("Generated child nodes: []")

        print("Current frontier:", Search._format_frontier(frontier_nodes, problem, mode))
        print("Explored/expanded nodes:", expanded_states)
        if message:
            print(message)
        print("-" * 45)

    @staticmethod
    def _finish(node, expanded_count, generated_count):
        return SearchResult(node, expanded_count, generated_count)

    # ---------- Uninformed Search Algorithms ----------

    @staticmethod
    def breadth_first_search(problem):
        """BFS expands level by level and finds the path with fewest edges."""
        frontier = deque([Node(problem.initial_state)])
        frontier_states = {problem.initial_state}
        explored = set()
        expanded_order = []
        step = 0
        expanded_count = 0
        generated_count = 0

        while frontier:
            node = frontier.popleft()
            frontier_states.remove(node.state)

            if node.state in explored:
                continue

            step += 1
            expanded_count += 1
            explored.add(node.state)
            expanded_order.append(node.state)

            if problem.is_goal(node.state):
                Search._print_step(
                    step,
                    node,
                    [],
                    list(frontier),
                    expanded_order,
                    message="Goal found!",
                )
                return Search._finish(node, expanded_count, generated_count)

            children = []
            for child in node.expand(problem):
                generated_count += 1
                children.append(child)
                if child.state not in explored and child.state not in frontier_states:
                    frontier.append(child)
                    frontier_states.add(child.state)

            Search._print_step(step, node, children, list(frontier), expanded_order)

        print("\n===== No solution found =====")
        return None

    @staticmethod
    def depth_first_search(problem):
        """Standard graph DFS with explored nodes and current-path cycle checks."""
        frontier = [Node(problem.initial_state)]
        explored = set()
        expanded_order = []
        step = 0
        expanded_count = 0
        generated_count = 0

        while frontier:
            node = frontier.pop()

            if node.state in explored:
                print(f"Skipped {node.state}: already explored.")
                continue

            step += 1
            expanded_count += 1
            explored.add(node.state)
            expanded_order.append(node.state)

            if problem.is_goal(node.state):
                Search._print_step(
                    step,
                    node,
                    [],
                    frontier,
                    expanded_order,
                    message="Goal found!",
                )
                return Search._finish(node, expanded_count, generated_count)

            children = node.expand(problem)
            generated_count += len(children)
            path_states = Search._path_states(node)

            for child in reversed(children):
                if child.state in path_states:
                    continue
                if child.state not in explored:
                    frontier.append(child)

            Search._print_step(step, node, children, frontier, expanded_order)

        print("\n===== No solution found =====")
        return None

    @staticmethod
    def uniform_cost_search(problem):
        """UCS always selects the frontier node with the smallest path cost."""
        start_node = Node(problem.initial_state)
        frontier = []
        counter = 0
        heapq.heappush(frontier, (0, counter, start_node))
        best_cost = {problem.initial_state: 0}
        expanded = set()
        expanded_order = []
        step = 0
        expanded_count = 0
        generated_count = 0

        while frontier:
            _, _, node = heapq.heappop(frontier)

            if node.state in expanded:
                print(f"Skipped {node.state}: a lower-cost path was already expanded.")
                continue
            if node.path_cost > best_cost.get(node.state, float("inf")):
                print(f"Skipped {node.state}: a better frontier path already exists.")
                continue

            step += 1
            expanded_count += 1
            expanded.add(node.state)
            expanded_order.append(node.state)

            if problem.is_goal(node.state):
                Search._print_step(
                    step,
                    node,
                    [],
                    [item[2] for item in frontier],
                    expanded_order,
                    message="Goal found!",
                )
                return Search._finish(node, expanded_count, generated_count)

            children = node.expand(problem)
            generated_count += len(children)

            for child in children:
                if child.state in expanded:
                    continue
                if child.path_cost < best_cost.get(child.state, float("inf")):
                    best_cost[child.state] = child.path_cost
                    counter += 1
                    heapq.heappush(frontier, (child.path_cost, counter, child))

            Search._print_step(step, node, children, [item[2] for item in frontier], expanded_order)

        print("\n===== No solution found =====")
        return None

    @staticmethod
    def depth_limited_search(problem, depth_limit):
        """DFS that refuses to search below the given depth limit."""
        result, _, _ = Search._depth_limited_search(problem, depth_limit)
        return result

    @staticmethod
    def _depth_limited_search(problem, depth_limit):
        frontier = [Node(problem.initial_state)]
        expanded_order = []
        step = 0
        expanded_count = 0
        generated_count = 0

        while frontier:
            node = frontier.pop()

            step += 1
            expanded_count += 1
            expanded_order.append(node.state)

            if problem.is_goal(node.state):
                Search._print_step(
                    step,
                    node,
                    [],
                    frontier,
                    expanded_order,
                    message=f"Goal found at depth {node.depth}.",
                )
                return Search._finish(node, expanded_count, generated_count), expanded_count, generated_count

            if node.depth == depth_limit:
                Search._print_step(
                    step,
                    node,
                    [],
                    frontier,
                    expanded_order,
                    message=f"Depth limit {depth_limit} reached; node is not expanded.",
                )
                continue

            children = node.expand(problem)
            generated_count += len(children)
            path_states = Search._path_states(node)

            for child in reversed(children):
                if child.state not in path_states:
                    frontier.append(child)

            Search._print_step(step, node, children, frontier, expanded_order)

        print(f"\n===== No solution found within depth limit {depth_limit} =====")
        return None, expanded_count, generated_count

    @staticmethod
    def iterative_deepening_search(problem, max_depth=20):
        """Run DLS from depth 0 up to max_depth."""
        total_expanded = 0
        total_generated = 0

        for depth_limit in range(max_depth + 1):
            print(f"\n========== IDDFS iteration: depth limit {depth_limit} ==========")
            result, expanded_count, generated_count = Search._depth_limited_search(problem, depth_limit)
            total_expanded += expanded_count
            total_generated += generated_count
            if result:
                result.expanded_count = total_expanded
                result.generated_count = total_generated
                return result

        print(f"\n===== No solution found up to max depth {max_depth} =====")
        return None

    # ---------- Informed Search Algorithms ----------

    @staticmethod
    def greedy_search(problem):
        """Greedy best-first search selects the smallest h(n)."""
        return Search._best_first_search(
            problem,
            priority_function=lambda node: problem.heuristic(node.state),
            mode="greedy",
        )

    @staticmethod
    def astar_search(problem):
        """A* selects the smallest f(n) = g(n) + h(n)."""
        return Search._best_first_search(
            problem,
            priority_function=lambda node: node.path_cost + problem.heuristic(node.state),
            mode="astar",
        )

    @staticmethod
    def _best_first_search(problem, priority_function, mode):
        start_node = Node(problem.initial_state)
        frontier = []
        counter = 0
        heapq.heappush(frontier, (priority_function(start_node), counter, start_node))
        best_cost = {problem.initial_state: 0}
        expanded = set()
        expanded_order = []
        step = 0
        expanded_count = 0
        generated_count = 0

        while frontier:
            _, _, node = heapq.heappop(frontier)

            if mode == "astar" and node.path_cost > best_cost.get(
                node.state, float("inf")
            ):
                print(f"Skipped {node.state}: a better frontier path already exists.")
                continue
            if node.state in expanded:
                print(f"Skipped {node.state}: already expanded.")
                continue

            step += 1
            expanded_count += 1
            expanded.add(node.state)
            expanded_order.append(node.state)

            if problem.is_goal(node.state):
                Search._print_step(
                    step,
                    node,
                    [],
                    [item[2] for item in frontier],
                    expanded_order,
                    problem=problem,
                    mode=mode,
                    message="Goal found!",
                )
                return Search._finish(node, expanded_count, generated_count)

            children = node.expand(problem)
            generated_count += len(children)

            for child in children:
                if mode != "astar" and child.state in expanded:
                    continue

                # Greedy is ordered by h(n), but keeping the cheapest known g(n)
                # prevents worse duplicate paths from crowding the frontier.
                if child.path_cost < best_cost.get(child.state, float("inf")):
                    best_cost[child.state] = child.path_cost
                    if mode == "astar":
                        expanded.discard(child.state)
                    counter += 1
                    heapq.heappush(frontier, (priority_function(child), counter, child))

            Search._print_step(
                step,
                node,
                children,
                [item[2] for item in frontier],
                expanded_order,
                problem=problem,
                mode=mode,
            )

        print("\n===== No solution found =====")
        return None
