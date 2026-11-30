from graph import dijkstra


def nearest_neighbor_route(graph, depot, stops):
    distance = {node: dijkstra(graph, node) for node in [depot] + stops}

    route = [depot]
    total = 0
    current = depot
    remaining = list(stops)

    while remaining:
        nearest = min(remaining, key=lambda stop: distance[current][stop])
        total += distance[current][nearest]
        route.append(nearest)
        remaining.remove(nearest)
        current = nearest

    total += distance[current][depot]
    route.append(depot)

    return route, total