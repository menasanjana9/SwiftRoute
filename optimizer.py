from dijkstra import shortest_path


def optimize_route(graph, start, stops):
    """
    Multi-stop delivery route optimizer.

    This is a simplified Traveling Salesman Problem: given a start point
    and a set of stops, find an order to visit them that minimizes total
    travel distance.

    True TSP is NP-hard (checking every ordering of n stops is O(n!)).
    Instead we use the Nearest Neighbor heuristic:
        - From the current location, go to whichever unvisited stop
          is closest (using Dijkstra for the "closest" calculation).
        - Repeat until all stops are visited.

    This runs in polynomial time and gives a *good* (not always optimal)
    route -- the standard real-world tradeoff, and a great thing to be
    able to explain in an interview.

    Returns: (visit_order, total_distance, full_step_by_step_path)
    """
    remaining = set(stops)
    current = start
    visit_order = [start]
    full_path = [start]
    total_distance = 0

    while remaining:
        best_stop = None
        best_dist = float("inf")
        best_path = None

        for stop in remaining:
            path, dist = shortest_path(graph, current, stop)
            if dist < best_dist:
                best_dist = dist
                best_stop = stop
                best_path = path

        if best_stop is None:
            break  # remaining stops are unreachable

        visit_order.append(best_stop)
        total_distance += best_dist
        full_path.extend(best_path[1:])  # skip duplicate current node
        current = best_stop
        remaining.remove(best_stop)

    return visit_order, total_distance, full_path