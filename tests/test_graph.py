import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from graphs.adjacency_list import build_adjacency_list
from graphs.adjacency_matrix import build_adjacency_matrix
from graphs.dot_converter import to_dot
from graphs.edge_list import build_edge_list
from graphs.graph_io import read_graph
from graphs.incidence_matrix import build_incidence_matrix


def write_temp_json(data):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return path


class TestGraph(unittest.TestCase):
    def test_read_graph(self):
        path = write_temp_json({
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [{"from": "A", "to": "B"}, {"from": "B", "to": "C"}],
        })
        try:
            graph = read_graph(path)
        finally:
            os.unlink(path)
        self.assertEqual(graph, {
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C")],
        })

    def test_adjacency_matrix_undirected(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C")],
        }
        matrix = build_adjacency_matrix(graph)
        self.assertEqual(matrix, [
            [0, 1, 0],
            [1, 0, 1],
            [0, 1, 0],
        ])

    def test_adjacency_matrix_directed(self):
        graph = {
            "directed": True,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C"), ("A", "C")],
        }
        matrix = build_adjacency_matrix(graph)
        self.assertEqual(matrix, [
            [0, 1, 1],
            [0, 0, 1],
            [0, 0, 0],
        ])

    def test_incidence_matrix_undirected(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C")],
        }
        matrix = build_incidence_matrix(graph)
        self.assertEqual(matrix, [
            [1, 0],
            [1, 1],
            [0, 1],
        ])

    def test_incidence_matrix_directed(self):
        graph = {
            "directed": True,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C"), ("A", "C")],
        }
        matrix = build_incidence_matrix(graph)
        self.assertEqual(matrix, [
            [-1, 0, -1],
            [1, -1, 0],
            [0, 1, 1],
        ])

    def test_adjacency_list_with_isolated_vertex(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B", "C", "D"],
            "edges": [("A", "B")],
        }
        adjacency = build_adjacency_list(graph)
        self.assertEqual(adjacency, {"A": ["B"], "B": ["A"], "C": [], "D": []})

    def test_edge_list(self):
        graph = {
            "directed": True,
            "vertices": ["A", "B", "C"],
            "edges": [("A", "B"), ("B", "C"), ("A", "B")],
        }
        edges = build_edge_list(graph)
        self.assertEqual(edges, [("A", "B"), ("B", "C"), ("A", "B")])

    def test_dot_undirected(self):
        graph = {
            "directed": False,
            "vertices": ["A", "B"],
            "edges": [("A", "B")],
        }
        dot = to_dot(graph)
        self.assertEqual(dot, 'graph G {\n    "A";\n    "B";\n    "A" -- "B";\n}')

    def test_dot_directed(self):
        graph = {
            "directed": True,
            "vertices": ["A", "B"],
            "edges": [("A", "B")],
        }
        dot = to_dot(graph)
        self.assertEqual(dot, 'digraph G {\n    "A";\n    "B";\n    "A" -> "B";\n}')

    def test_read_graph_unknown_vertex_or_loop(self):
        cases = [
            {
                "directed": False,
                "vertices": ["A", "B"],
                "edges": [{"from": "A", "to": "Z"}],
            },
            {
                "directed": False,
                "vertices": ["A", "B"],
                "edges": [{"from": "A", "to": "A"}],
            },
        ]
        for data in cases:
            path = write_temp_json(data)
            try:
                with self.assertRaises(ValueError):
                    read_graph(path)
            finally:
                os.unlink(path)


if __name__ == "__main__":
    unittest.main()
