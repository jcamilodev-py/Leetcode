from collections import defaultdict
import heapq


class Solution:
    def secondMinimum(self, n: int, edges: list[list[int]], time: int, change: int) -> int:

        adj = defaultdict(list)

        for u, v in edges:
            adj[u-1].append(v-1)
            adj[v-1].append(u-1)

        dist1 = [float("inf")] * n
        dist2 = [float("inf")] * n

        dist1[0] = 0

        h = [(0, 0)]
        while h:

            t, u = heapq.heappop(h)

            if t > dist2[u]:
                continue

            for v in adj[u]:
                if (t // change) % 2 == 0:
                    nt = t + time
                else:
                    nt = (t // change + 1) * change + time

                if nt < dist1[v]:
                    dist2[v] = dist1[v]
                    dist1[v] = nt
                    heapq.heappush(h, (nt, v))
                elif dist1[v] < nt < dist2[v]:
                    dist2[v] = nt
                    heapq.heappush(h, (nt, v))

        return dist2[n-1]



s = Solution()
print(s.secondMinimum(n = 2, edges = [[1,2]], time = 3, change = 2))