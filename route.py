
def nearest_neighbor(graph, start):

    unvisited = set(graph.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:

        nearest = None
        shortest_distance = float("inf")

        for neighbor, distance in graph[current].items():

            if neighbor in unvisited and distance < shortest_distance:
                nearest = neighbor
                shortest_distance = distance

        if nearest is None:
            break

        route.append(nearest)
        total_distance += shortest_distance

        current = nearest
        unvisited.remove(current)

    if start in graph[current]:
        total_distance += graph[current][start]
        route.append(start)

    return route, total_distance
