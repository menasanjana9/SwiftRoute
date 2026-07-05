from graph import Graph
from dijkstra import shortest_path
from optimizer import optimize_route


def build_sample_city():
    """A small sample road network. Replace with your own city / data later."""
    g = Graph()
    g.add_road("Warehouse", "StopA", 4)
    g.add_road("Warehouse", "StopB", 8)
    g.add_road("StopA", "StopC", 3)
    g.add_road("StopA", "StopB", 2)
    g.add_road("StopB", "StopD", 5)
    g.add_road("StopC", "StopD", 6)
    g.add_road("StopC", "StopE", 7)
    g.add_road("StopD", "StopE", 2)
    return g


def main():
    city = build_sample_city()

    print("=== Shortest path (Dijkstra) ===")
    path, dist = shortest_path(city, "Warehouse", "StopE")
    print(f"Warehouse -> StopE : {' -> '.join(path)} (distance: {dist})\n")

    print("=== Multi-stop delivery route (Nearest Neighbor) ===")
    stops = ["StopA", "StopC", "StopD", "StopE"]
    order, total, full_path = optimize_route(city, "Warehouse", stops)
    print(f"Visit order   : {' -> '.join(order)}")
    print(f"Total distance: {total}")
    print(f"Full path     : {' -> '.join(full_path)}")


if __name__ == "__main__":
    main()