from collections import defaultdict
import heapq


class Solution:
    def minCost(self, maxTime: int, edges: list[list[int]], passingFees: list[int]) -> int:
        n = len(passingFees)

        adj = defaultdict(list)

        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))

        dist = [[float("inf")] * (maxTime + 1) for _ in range(n)]

        dist[0][0] = passingFees[0]

        h = [(passingFees[0], 0, 0)]

        while h:
            c, u, t = heapq.heappop(h)

            if u == n-1:
                return c
            if c > dist[u][t] or t > maxTime:
                continue

            for v, w in adj[u]:
                nt = t + w
                nc = c + passingFees[v]
                if nt <= maxTime:
                    if nc < dist[v][nt]:
                        dist[v][nt] = nc
                        heapq.heappush(h, (nc, v, nt))
        return -1






s = Solution()
print(s.minCost(maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]], passingFees = [5,1,2,20,20,3]))