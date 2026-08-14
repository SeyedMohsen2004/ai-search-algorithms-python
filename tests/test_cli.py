import subprocess
import sys

from conftest import PROJECT_ROOT


def test_cli_astar_smoke():
    completed = subprocess.run(
        [
            sys.executable,
            "src/main.py",
            "data_test/graph_simple1.txt",
            "7",
        ],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert completed.returncode == 0
    assert "Search successful" in completed.stdout
    assert "Path: A -> B -> C" in completed.stdout
    assert "Total cost: 7.0" in completed.stdout

