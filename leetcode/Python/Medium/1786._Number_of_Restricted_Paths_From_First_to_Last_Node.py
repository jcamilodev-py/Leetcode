from collections import defaultdict
import heapq


class Solution:
    def countRestrictedPaths(self, n: int, edges: list[list[int]]) -> int:
        mod = 10 ** 9 + 7
        adj = defaultdict(list)

        for u, v, w in edges:
            adj[u-1].append((v-1, w))
            adj[v-1].append((u-1, w))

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
                    heapq.heappush(h, (d+w, v))

        dp = [0] * n

        dp[n-1] = 1


        for u in sorted(range(n), key=lambda x:dist[x]):
            for v, w in adj[u]:
                if dist[v] < dist[u]:
                    dp[u] = (dp[u] + dp[v]) % mod


        return dp[0]


        


s = Solution()
print(s.countRestrictedPaths(5 ,[[1,2,3],[1,3,3],[2,3,1],[1,4,2],[5,2,2],[3,5,1],[5,4,10]]))