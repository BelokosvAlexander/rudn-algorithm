import sys

from graphs.graph_io import read_graph


def build_edge_list(graph):
    return [(a, b) for a, b in graph["edges"]]


def main(argv):
    path = argv[1] if len(argv) > 1 else "graph.json"
    for a, b in build_edge_list(read_graph(path)):
        print(a + " " + b)


if __name__ == "__main__":
    main(sys.argv)
