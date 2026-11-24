import sys

from .graph_io import read_graph


def build_incidence_matrix(graph):
    vertices = graph["vertices"]
    edges = graph["edges"]
    index = {}
    for i, vertex in enumerate(vertices):
        index[vertex] = i
    matrix = []
    for _ in range(len(vertices)):
        matrix.append([0] * len(edges))
    for column, edge in enumerate(edges):
        source, target = edge
        if graph["directed"]:
            matrix[index[source]][column] = -1
            matrix[index[target]][column] = 1
        else:
            matrix[index[source]][column] = 1
            matrix[index[target]][column] = 1
    return matrix


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "graph.json"
    graph = read_graph(path)
    matrix = build_incidence_matrix(graph)
    for row in matrix:
        print(" ".join(str(value) for value in row))


if __name__ == "__main__":
    main()
