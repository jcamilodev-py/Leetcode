import heapq
from typing import List


class Solution:
    def findAnswer(self, n: int, edges: List[List[int]]) -> List[bool]:
        adj = {i: [] for i in range(n)}

        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))

        def dijkstra(src):
            dist = [float("inf")] * n

            dist[src] = 0

            h = [(0, src)]

            while h:
                d, u = heapq.heappop(h)

                if d > dist[u]:
                    continue

                for v, w in adj[u]:
                    if d + w < dist[v]:
                        dist[v] = d + w

                        heapq.heappush(h, (dist[v], v))
            return dist
        d1, d2 = dijkstra(0), dijkstra(n-1)

        ans = [False] * len(edges)

        if d1[n-1] == float("inf"):
            return ans

        for i, (u, v, w) in enumerate(edges):
            if d1[u] + w + d2[v] == d1[n-1] or d1[v] + w + d2[u] == d1[n-1]:
                ans[i] = True

        return ans





s = Solution()
print(s.findAnswer(n = 6, edges = [[0,1,4],[0,2,1],[1,3,2],[1,4,3],[1,5,1],[2,3,1],[3,5,3],[4,5,2]]))