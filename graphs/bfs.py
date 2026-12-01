import sys

from graphs.adjacency_list import build_adjacency_list
from graphs.graph_io import read_graph


def bfs(graph, start):
    adjacency = build_adjacency_list(graph)
    if start not in adjacency:
        raise ValueError("unknown start vertex: %r" % start)
    visited = {start}
    queue = [start]
    order = []
    head = 0
    while head < len(queue):
        vertex = queue[head]
        head += 1
        order.append(vertex)
        for neighbor in adjacency[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def main(argv):
    if len(argv) < 3:
        raise SystemExit("usage: python -m graphs.bfs <path> <start>")
    graph = read_graph(argv[1])
    print(" ".join(bfs(graph, argv[2])))


if __name__ == "__main__":
    main(sys.argv)
