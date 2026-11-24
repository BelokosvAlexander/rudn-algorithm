import sys

from .graph_io import read_graph


def build_adjacency_matrix(graph):
    vertices = graph["vertices"]
    index = {}
    for i, vertex in enumerate(vertices):
        index[vertex] = i
    size = len(vertices)
    matrix = []
    for _ in range(size):
        matrix.append([0] * size)
    for source, target in graph["edges"]:
        matrix[index[source]][index[target]] += 1
        if not graph["directed"]:
            matrix[index[target]][index[source]] += 1
    return matrix


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "graph.json"
    graph = read_graph(path)
    matrix = build_adjacency_matrix(graph)
    for row in matrix:
        print(" ".join(str(value) for value in row))


if __name__ == "__main__":
    main()
