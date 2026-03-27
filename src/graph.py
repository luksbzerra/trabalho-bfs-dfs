class Graph:
    def __init__(self, V):
        self.V = V
        self.adj = [[] for _ in range(V)]

    def add_edge(self, v, w):
        self.adj[v].append(w)
        self.adj[w].append(v)

    def adjacent(self, v):
        return self.adj[v]

    @staticmethod
    def from_file(path):
        with open(path, "r") as f:
            lines = [line.strip() for line in f if line.strip()]

        V = int(lines[0])
        E = int(lines[1])

        g = Graph(V)

        for i in range(2, 2 + E):
            v, w = map(int, lines[i].split())
            g.add_edge(v, w)

        return g