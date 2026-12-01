import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from graphs.bfs import bfs


class TestBfs(unittest.TestCase):
    def test_undirected_level_order(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C", "D", "E"],
            "edges": [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E")],
        }
        self.assertEqual(bfs(graph, "A"), ["A", "B", "C", "D", "E"])

    def test_directed_uses_outgoing_edges(self):
        graph = {
            "directed": True,
            "vertices": ["A", "B", "C", "D"],
            "edges": [("A", "B"), ("B", "C"), ("D", "A")],
        }
        self.assertEqual(bfs(graph, "A"), ["A", "B", "C"])

    def test_disconnected_returns_only_reachable_component(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C", "D"],
            "edges": [("A", "B"), ("C", "D")],
        }
        self.assertEqual(bfs(graph, "A"), ["A", "B"])

    def test_cycles_no_duplicates(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C"), ("C", "A")],
        }
        result = bfs(graph, "A")
        self.assertEqual(sorted(result), ["A", "B", "C"])
        self.assertEqual(len(result), len(set(result)))

    def test_isolated_vertex(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B")],
        }
        self.assertEqual(bfs(graph, "C"), ["C"])

    def test_invalid_start_raises(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B"],
            "edges": [("A", "B")],
        }
        with self.assertRaises(ValueError):
            bfs(graph, "Z")

    def test_empty_graph_raises(self):
        graph = {"directed": False, "vertices": [], "edges": []}
        with self.assertRaises(ValueError):
            bfs(graph, "A")

    def test_parallel_edges_no_duplicates(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("A", "B"), ("B", "C"), ("B", "C")],
        }
        self.assertEqual(bfs(graph, "A"), ["A", "B", "C"])

    def test_input_graph_not_modified(self):
        graph = {
            "directed": True,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C")],
        }
        snapshot = {
            "directed": graph["directed"],
            "vertices": list(graph["vertices"]),
            "edges": list(graph["edges"]),
        }
        bfs(graph, "A")
        self.assertEqual(graph, snapshot)

    def test_large_graph_queue(self):
        count = 10000
        vertices = [str(i) for i in range(count)]
        edges = [(str(i), str(i + 1)) for i in range(count - 1)]
        graph = {"directed": False, "vertices": vertices, "edges": edges}
        self.assertEqual(bfs(graph, "0"), vertices)


if __name__ == "__main__":
    unittest.main()
