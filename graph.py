class Graph:
    """
    A weighted, undirected graph representing a city's road network.
    Locations (e.g. 'Warehouse', 'StopA') are nodes.
    Roads between them are edges with a distance/time weight.

    Internally stored as an adjacency list:
        { 'Warehouse': {'StopA': 5, 'StopB': 8}, ... }
    Adjacency list is used (not a matrix) because real road networks are
    sparse -- most locations don't connect directly to most others.
    """

    def __init__(self):
        self.adjacency = {}

    def add_location(self, name):
        self.adjacency.setdefault(name, {})

    def add_road(self, a, b, weight, bidirectional=True):
        self.add_location(a)
        self.add_location(b)
        self.adjacency[a][b] = weight
        if bidirectional:
            self.adjacency[b][a] = weight

    def neighbors(self, node):
        return self.adjacency.get(node, {})

    def locations(self):
        return list(self.adjacency.keys())

    def __repr__(self):
        lines = []
        for node, edges in self.adjacency.items():
            for neighbor, weight in edges.items():
                lines.append(f"{node} -> {neighbor} ({weight})")
        return "\n".join(lines)