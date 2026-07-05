# SwiftRoute — Multi-Stop Delivery Route Optimizer

SwiftRoute models a city's road network as a weighted graph and computes
efficient delivery routes for a vehicle that must visit multiple stops
starting from a single warehouse.

## Why this project

Shortest-path finding (A to B) is a solved, well-known problem.
Real logistics problems are harder: *given many stops, what's the best
order to visit them?* That's a form of the Traveling Salesman Problem
(TSP) — NP-hard in its exact form. This project shows both:

1. **Dijkstra's Algorithm** — shortest path between any two points.
2. **Nearest Neighbor Heuristic** — a practical, polynomial-time approach
   to the multi-stop routing problem, built on top of Dijkstra.

## How it works

- `graph.py` — adjacency-list graph representing locations and roads.
- `dijkstra.py` — finds the shortest path/distance between two locations
  using a min-heap priority queue.
- `optimizer.py` — given a start point and a list of stops, repeatedly
  travels to the nearest unvisited stop until all are visited.
- `main.py` — builds a sample city and demonstrates both algorithms.

## Running it

```bash
python3 main.py
```

## Example output

```
=== Shortest path (Dijkstra) ===
Warehouse -> StopE : Warehouse -> StopA -> StopB -> StopD -> StopE (distance: 13)

=== Multi-stop delivery route (Nearest Neighbor) ===
Visit order   : Warehouse -> StopA -> StopC -> StopD -> StopE
Total distance: 15
Full path     : Warehouse -> StopA -> StopC -> StopD -> StopE
```

## Complexity

- Dijkstra: O((V + E) log V) using a binary heap.
- Nearest Neighbor optimizer: O(k^2 · (V + E) log V), where k = number of
  stops (calls Dijkstra between every pair of remaining stops/current
  location).

## Possible extensions

These are good next steps if you want to keep developing this project:

- **Traffic-aware weights**: make edge weights time-dependent (e.g. higher
  "cost" during rush hour) instead of pure distance.
- **A\* search**: replace Dijkstra with A* using straight-line distance as
  a heuristic, for faster pathfinding on larger graphs.
- **Real map data**: pull real coordinates/roads from OpenStreetMap
  (via the `osmnx` Python library) instead of a hand-built sample graph.
- **2-opt improvement**: after Nearest Neighbor gives an initial route,
  run a 2-opt pass to swap pairs of stops and reduce total distance
  further — a classic way to improve a heuristic TSP solution.
- **Visualization**: plot the graph and highlight the chosen route using
  `matplotlib` + `networkx`.

## Author's note

This models a real logistics problem (multi-stop delivery routing) using
graph theory and a well-known algorithmic tradeoff: exact optimization
(TSP) is computationally infeasible at scale, so a heuristic is used
instead — the same tradeoff real routing systems (delivery apps, ride
shares) make in practice.