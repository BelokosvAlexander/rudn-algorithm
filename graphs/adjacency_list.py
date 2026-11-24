import sys

from graphs.graph_io import read_graph


def build_adjacency_list(graph):
    adjacency = {vertex: [] for vertex in graph["vertices"]}
    for a, b in graph["edges"]:
        adjacency[a].append(b)
        if not graph["directed"]:
            adjacency[b].append(a)
    return adjacency


def main(argv):
    path = argv[1] if len(argv) > 1 else "graph.json"
    adjacency = build_adjacency_list(read_graph(path))
    for vertex, neighbors in adjacency.items():
        print((vertex + ": " + " ".join(neighbors)).rstrip())


if __name__ == "__main__":
    main(sys.argv)
