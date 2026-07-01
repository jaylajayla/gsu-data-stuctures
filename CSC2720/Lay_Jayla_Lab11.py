# Adjacency list representing graph
adj = [
    [1, 3],
    [2],
    [4],
    [],
    [0,3],
    [2]
]

def extract_cycle(adj, start, visited=None, current_path=None):
    if visited is None:
        visited = []
    if current_path is None:
        current_path = []

    current_path.append(start)
    for neighbor in adj[start]:
        if neighbor in current_path:
            idx = current_path.index(neighbor)
            cycle = current_path[idx:] + [neighbor]
            return cycle
        elif neighbor not in visited:
            result = extract_cycle(adj, neighbor, visited, current_path)
            if result:
                return result

    current_path.remove(start)
    visited.append(start)
    return []


print(extract_cycle(adj, 0))  # [0, 1, 2, 4, 0]
print(extract_cycle(adj, 1))  # [1, 2, 4, 0, 1]
print(extract_cycle(adj, 3))  # []