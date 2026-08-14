import pytest

from main import load_graph_problem
from problem import GraphProblem
from search import Search

from conftest import PROJECT_ROOT


SIMPLE_GRAPH_1 = PROJECT_ROOT / "data_test" / "graph_simple1.txt"
SIMPLE_GRAPH_2 = PROJECT_ROOT / "data_test" / "graph_simple2.txt"


def path_states(result):
    return [node.state for node in result.path()]


def test_bfs_prefers_shallowest_weighted_route():
    result = Search.breadth_first_search(load_graph_problem(SIMPLE_GRAPH_1))

    assert path_states(result) == ["A", "C"]
    assert result.path_cost == 10


def test_ucs_finds_lowest_cost_route():
    result = Search.uniform_cost_search(load_graph_problem(SIMPLE_GRAPH_1))

    assert path_states(result) == ["A", "B", "C"]
    assert result.path_cost == 7


def test_astar_finds_lowest_cost_route():
    result = Search.astar_search(load_graph_problem(SIMPLE_GRAPH_1))

    assert path_states(result) == ["A", "B", "C"]
    assert result.path_cost == 7


def test_astar_reopens_state_for_admissible_inconsistent_heuristic():
    problem = GraphProblem(
        "S",
        "G",
        {
            "S": {"A": 2, "B": 1},
            "A": {"S": 2, "B": 0.5, "G": 2},
            "B": {"S": 1, "A": 0.5},
            "G": {"A": 2},
        },
        {
            "S": {"G": 0},
            "A": {"G": 0},
            "B": {"G": 2.5},
            "G": {"G": 0},
        },
    )

    result = Search.astar_search(problem)

    assert path_states(result) == ["S", "B", "A", "G"]
    assert result.path_cost == 3.5


def test_greedy_follows_heuristic_not_weighted_cost():
    result = Search.greedy_search(load_graph_problem(SIMPLE_GRAPH_1))

    assert path_states(result) == ["A", "C"]
    assert result.path_cost == 10


def test_dfs_finds_route_and_terminates_with_cycle():
    problem = GraphProblem(
        "A",
        "D",
        {
            "A": {"B": 1},
            "B": {"A": 1, "C": 1},
            "C": {"B": 1, "A": 1, "D": 1},
            "D": {},
        },
        {},
    )

    result = Search.depth_first_search(problem)
    states = path_states(result)

    assert states[0] == "A"
    assert states[-1] == "D"
    assert len(states) == len(set(states))


def test_dls_respects_depth_limit():
    problem = load_graph_problem(SIMPLE_GRAPH_2)

    assert Search.depth_limited_search(problem, depth_limit=1) is None

    result = Search.depth_limited_search(problem, depth_limit=2)
    assert result is not None
    assert result.node.depth <= 2
    assert path_states(result)[-1] == "D"


def test_iddfs_respects_max_depth_and_finds_shallow_solution():
    problem = load_graph_problem(SIMPLE_GRAPH_2)

    assert Search.iterative_deepening_search(problem, max_depth=1) is None

    result = Search.iterative_deepening_search(problem, max_depth=2)
    assert result is not None
    assert result.node.depth == 2
    assert path_states(result)[-1] == "D"


@pytest.mark.parametrize(
    "algorithm",
    [
        Search.breadth_first_search,
        Search.uniform_cost_search,
        Search.astar_search,
    ],
)
def test_disconnected_graph_returns_none(algorithm):
    problem = GraphProblem(
        "A",
        "C",
        {"A": {"B": 1}, "B": {"A": 1}, "C": {}},
        {},
    )

    assert algorithm(problem) is None


@pytest.mark.parametrize(
    "algorithm",
    [Search.breadth_first_search, Search.astar_search],
)
def test_start_equal_to_goal(algorithm):
    problem = GraphProblem("A", "A", {"A": {}}, {})

    result = algorithm(problem)

    assert path_states(result) == ["A"]
    assert result.path_cost == 0

