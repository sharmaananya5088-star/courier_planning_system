
# Graph and Dijkstra's Shortest Path Algorithm

import heapq

graph = {
    "Warehouse": {"A": 4, "B": 2},
    "A": {"Warehouse": 4, "B": 1, "C": 5},
    "B": {"Warehouse": 2, "A": 1, "C": 8, "D": 10},
    "C": {"A": 5, "B": 8, "D": 2, "E": 6},
    "D": {"B": 10, "C": 2, "E": 3},
    "E": {"C": 6, "D": 3, "F": 2},
    "F": {"E": 2}
}


def dijkstra(graph, start):

    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances
