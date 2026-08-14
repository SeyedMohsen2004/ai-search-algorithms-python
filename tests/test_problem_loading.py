from main import load_graph_problem

from conftest import PROJECT_ROOT


SIMPLE_GRAPH = PROJECT_ROOT / "data_test" / "graph_simple1.txt"


def test_load_graph_problem_parses_fixture():
    problem = load_graph_problem(SIMPLE_GRAPH)

    assert problem.initial_state == "A"
    assert problem.goal_state == "C"
    assert problem.graph["A"]["B"] == 5
    assert problem.graph["B"]["A"] == 5
    assert problem.graph["B"]["C"] == 2
    assert problem.graph["C"]["B"] == 2
    assert problem.heuristic("A") == 8
    assert problem.heuristic("B") == 2
    assert problem.heuristic("C") == 0


def test_load_graph_problem_applies_start_and_goal_overrides():
    problem = load_graph_problem(
        SIMPLE_GRAPH,
        initial_override="B",
        goal_override="A",
    )

    assert problem.initial_state == "B"
    assert problem.goal_state == "A"
    assert problem.graph["A"]["C"] == 10

