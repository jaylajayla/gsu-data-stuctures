import heapq

def dijkstra(graph, start):
    #Initialize distances: infinity for all nodes except start
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    #Priority queue to pick the node with smallest distance
    heap = [(0, start)]

    #Set to track visited nodes
    visited = set()

    while heap:
        current_distance, current_node = heapq.heappop(heap)

        if current_node in visited:
            continue
        visited.add(current_node)

        #Update distances for neighbors
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    return distances

def get_all_pairs_shortest_path(graph):
    nodes = list(graph.keys())
    n = len(nodes)
    #Initialize n x n matrix
    result = [[0]*n for _ in range(n)]

    #Run Dijkstra for each node
    for i, node in enumerate(nodes):
        distances = dijkstra(graph, node)
        for j, target in enumerate(nodes):
            result[i][j] = distances[target]

    return result

#Sample input graph
weightedGraph = {
 '0': [('1', 2), ('2', 8), ('3', 3)],
 '1': [('0', 2), ('5', 7)],
 '2': [('0', 8), ('3', 4), ('4', 2)],
 '3': [('0', 3), ('2', 4), ('4',1)],
 '4': [('2', 2), ('3', 1), ('5',12)],
 '5': [('4', 12), ('1', 7)]
}

#Compute shortest path matrix
matrix = get_all_pairs_shortest_path(weightedGraph)

#Print the matrix
for row in matrix:
    print(row)