import json


def read_graph(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, dict):
        raise ValueError("graph must be a JSON object")

    directed = data.get("directed")
    if not isinstance(directed, bool):
        raise ValueError("'directed' must be a bool")

    vertices = data.get("vertices")
    if not isinstance(vertices, list):
        raise ValueError("'vertices' must be a list")
    seen = set()
    for v in vertices:
        if not isinstance(v, str) or not v:
            raise ValueError("vertices must be non-empty strings")
        if v in seen:
            raise ValueError("duplicate vertex: %r" % v)
        seen.add(v)

    edges_raw = data.get("edges")
    if not isinstance(edges_raw, list):
        raise ValueError("'edges' must be a list")
    edges = []
    for e in edges_raw:
        if not isinstance(e, dict) or set(e.keys()) != {"from", "to"}:
            raise ValueError("each edge must be an object with 'from' and 'to'")
        u = e["from"]
        w = e["to"]
        if not isinstance(u, str) or not isinstance(w, str):
            raise ValueError("edge endpoints must be strings")
        if u not in seen or w not in seen:
            raise ValueError("edge endpoint is not a known vertex: %r, %r" % (u, w))
        if u == w:
            raise ValueError("loops are not allowed: %r" % u)
        edges.append((u, w))

    return {"directed": directed, "vertices": list(vertices), "edges": edges}
