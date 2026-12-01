import sys

from graphs.adjacency_list import build_adjacency_list
from graphs.graph_io import read_graph


def dfs(graph, start):
    if start not in graph["vertices"]:
        raise ValueError("unknown start vertex: %r" % start)
    adjacency = build_adjacency_list(graph)
    visited = set()
    order = []
    stack = [start]
    while stack:
        vertex = stack.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        order.append(vertex)
        for neighbor in reversed(adjacency[vertex]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def main(argv):
    path = argv[1] if len(argv) > 1 else "graph.json"
    if len(argv) <= 2:
        raise SystemExit("usage: python -m graphs.dfs <path> <start>")
    order = dfs(read_graph(path), argv[2])
    print(" ".join(order))


if __name__ == "__main__":
    main(sys.argv)
