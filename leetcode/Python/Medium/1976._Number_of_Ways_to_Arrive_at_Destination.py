from collections import defaultdict
import heapq


class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        mod = 10 ** 9 + 7

        adj = defaultdict(list)

        for u, v, w in roads:
            adj[u].append((v, w))
            adj[v].append((u, w))


        dist = [float("inf")] * n

        dist[n-1] = 0

        h = [(0, n-1)]

        while h:
            d, u = heapq.heappop(h)

            if d > dist[u]:
                continue

            for v, w in adj[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(h, (dist[v], v))

        dp = [0] * n

        dp[n-1] = 1


        for u in sorted(range(n), key=lambda x:dist[x]):
            for v, w in adj[u]:
                if dist[u] == dist[v] + w:
                    dp[u] = (dp[u] + dp[v]) % mod


        return dp[0]
            







s = Solution()
print(s.countPaths(n = 7, roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]]))