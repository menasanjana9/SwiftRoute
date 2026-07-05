import heapq


def shortest_path(graph, start, end):
    """
    Dijkstra's algorithm: finds the shortest path between `start` and `end`.

    Why a heap (priority queue)? At every step we need the unvisited node
    with the smallest known distance so far. A min-heap gives us that in
    O(log n) instead of scanning all nodes each time (O(n)).

    Returns: (path_as_list, total_distance)
             (None, float('inf')) if no path exists.
    """
    distances = {node: float("inf") for node in graph.locations()}
    distances[start] = 0
    previous = {}
    visited = set()
    pq = [(0, start)]  # (distance_so_far, node)

    while pq:
        current_dist, current = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == end:
            break

        for neighbor, weight in graph.neighbors(current).items():
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))

    # Reconstruct path by walking backwards through `previous`
    if end not in previous and end != start:
        return None, float("inf")

    path = [end]
    node = end
    while node != start:
        node = previous[node]
        path.append(node)
    path.reverse()

    return path, distances[end]