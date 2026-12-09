class Graph:

    def __init__(self, n: int, edges: list[list[int]]):
        self.floyd = [[float("inf")] * n for _ in range(n)]
        self.n = n
        for i in range(n):
            self.floyd[i][i] = 0

        for u, v, w in edges:
            self.floyd[u][v] = w

        for k in range(n):
            for i in range(n):
                for j in range(n):
                    self.floyd[i][j] = min(self.floyd[i][j], self.floyd[i][k] + self.floyd[k][j])

        

    def addEdge(self, edge: list[int]) -> None:
        u, v, w = edge

        for i in range(self.n):
            for j in range(self.n):
                self.floyd[i][j] = min(self.floyd[i][j], self.floyd[i][u] + w + self.floyd[v][j])

        return self.floyd
        

    def shortestPath(self, node1: int, node2: int) -> int:
        return self.floyd[node1][node2] if self.floyd[node1][node2] != float("inf") else -1
        


# Your Graph object will be instantiated and called as such:
# obj = Graph(n, edges)
# obj.addEdge(edge)
# param_2 = obj.shortestPath(node1,node2)

obj = Graph(4, [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]])
print(obj.shortestPath(3,2))
print(obj.shortestPath(0, 3))
print(obj.addEdge([1, 3, 4]))
print(obj.shortestPath(0, 3))

