def bfs_with_trace(graph_adj, start):
    visited = set()
    queue = [start]
    trace = []

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.add(node)

            trace.append({
                "current": node,
                "visited": list(visited),
                "queue": list(queue),
                "action": "visit_node"
            })

            queue.extend(graph_adj[node])

    return {
        "output": list(visited),
        "trace": trace
    }