import copy
import unittest

from graphs.dfs import dfs


class TestDfs(unittest.TestCase):
    def test_undirected_preorder(self):
        graph = {
            "directed": False,
            "vertices": ["a", "b", "c", "d"],
            "edges": [("a", "b"), ("a", "c"), ("b", "d")],
        }
        self.assertEqual(dfs(graph, "a"), ["a", "b", "d", "c"])

    def test_directed_uses_outgoing_edges(self):
        graph = {
            "directed": True,
            "vertices": ["a", "b", "c"],
            "edges": [("a", "b"), ("c", "a")],
        }
        self.assertEqual(dfs(graph, "a"), ["a", "b"])

    def test_disconnected_returns_only_reachable_component(self):
        graph = {
            "directed": False,
            "vertices": ["a", "b", "c", "d"],
            "edges": [("a", "b"), ("c", "d")],
        }
        self.assertEqual(dfs(graph, "a"), ["a", "b"])

    def test_cycle_visited_once(self):
        graph = {
            "directed": False,
            "vertices": ["a", "b", "c"],
            "edges": [("a", "b"), ("b", "c"), ("c", "a")],
        }
        self.assertEqual(dfs(graph, "a"), ["a", "b", "c"])

    def test_isolated_vertex(self):
        graph = {
            "directed": False,
            "vertices": ["a", "b", "c"],
            "edges": [("b", "c")],
        }
        self.assertEqual(dfs(graph, "a"), ["a"])

    def test_unknown_start_raises(self):
        graph = {
            "directed": False,
            "vertices": ["a", "b"],
            "edges": [("a", "b")],
        }
        with self.assertRaises(ValueError):
            dfs(graph, "z")

    def test_empty_graph_raises(self):
        graph = {"directed": False, "vertices": [], "edges": []}
        with self.assertRaises(ValueError):
            dfs(graph, "a")

    def test_parallel_edges_no_duplicates(self):
        graph = {
            "directed": True,
            "vertices": ["a", "b", "c"],
            "edges": [("a", "b"), ("a", "b"), ("b", "c"), ("b", "c")],
        }
        self.assertEqual(dfs(graph, "a"), ["a", "b", "c"])

    def test_input_graph_not_modified(self):
        graph = {
            "directed": False,
            "vertices": ["a", "b", "c"],
            "edges": [("a", "b"), ("b", "c")],
        }
        snapshot = copy.deepcopy(graph)
        dfs(graph, "a")
        self.assertEqual(graph, snapshot)

    def test_long_chain_no_recursion_error(self):
        size = 2000
        vertices = ["v%d" % i for i in range(size)]
        edges = [(vertices[i], vertices[i + 1]) for i in range(size - 1)]
        graph = {"directed": True, "vertices": vertices, "edges": edges}
        self.assertEqual(dfs(graph, "v0"), vertices)


if __name__ == "__main__":
    unittest.main()
