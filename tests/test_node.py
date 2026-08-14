from node import Node
from problem import GraphProblem


def test_child_tracks_depth_cost_path_and_solution():
    problem = GraphProblem(
        "A",
        "C",
        {"A": {"B": 2}, "B": {"C": 3}, "C": {}},
        {},
    )

    root = Node("A")
    child = root.expand(problem)[0]
    grandchild = child.expand(problem)[0]

    assert child.depth == 1
    assert grandchild.depth == 2
    assert grandchild.path_cost == 5
    assert [node.state for node in grandchild.path()] == ["A", "B", "C"]
    assert grandchild.solution() == ["B", "C"]

