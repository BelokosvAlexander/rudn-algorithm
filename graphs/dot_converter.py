import json
import sys


def to_dot(graph):
    keyword = 'digraph' if graph['directed'] else 'graph'
    connector = '->' if graph['directed'] else '--'
    lines = [f'{keyword} G {{']
    for vertex in graph['vertices']:
        lines.append(f'    {json.dumps(vertex, ensure_ascii=False)};')
    for source, target in graph['edges']:
        left = json.dumps(source, ensure_ascii=False)
        right = json.dumps(target, ensure_ascii=False)
        lines.append(f'    {left} {connector} {right};')
    lines.append('}')
    return '\n'.join(lines)


def main():
    from graphs import graph_io
    path = sys.argv[1] if len(sys.argv) > 1 else 'graph.json'
    graph = graph_io.read_graph(path)
    print(to_dot(graph))


if __name__ == '__main__':
    main()
