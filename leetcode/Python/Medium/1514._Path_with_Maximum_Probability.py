import heapq


class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        adj = {i:[] for i in range(n)}

        for (u, v), w in zip(edges, succProb):
            adj[u].append((v, w))
            adj[v].append((u, w))

        dist = [float('-inf')] * n

        dist[start_node] = -1.0

        h = [(-1.0, start_node)]

        while h:
            d, u = heapq.heappop(h)

            d*=-1
            if d < dist[u]:
                continue

            for v, w in adj[u]:
                if d * w > dist[v]:
                    dist[v] = d * w
                    heapq.heappush(h, (dist[v]*-1, v))

        return dist[end_node] if dist[end_node] != float("-inf") else 0




s = Solution()
print(s.maxProbability(n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start_node = 0, end_node = 2))