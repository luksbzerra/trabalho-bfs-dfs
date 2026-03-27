class DepthFirstPaths:
    def __init__(self, graph, source):
        self.source = source
        self.marked = [False] * graph.V
        self.edge_to = [-1] * graph.V
        self.visit_order = []

        self._dfs(graph, source)

    def _dfs(self, graph, v):
        self.marked[v] = True
        self.visit_order.append(v)

        for w in graph.adjacent(v):
            if not self.marked[w]:
                self.edge_to[w] = v
                self._dfs(graph, w)

    def has_path_to(self, v):
        return self.marked[v]

    def path_to(self, v):
        if not self.has_path_to(v):
            return None

        path = []
        x = v
        while x != self.source:
            path.append(x)
            x = self.edge_to[x]
        path.append(self.source)
        path.reverse()
        return path

    def reachable_vertices(self):
        return [v for v in range(len(self.marked)) if self.marked[v]]