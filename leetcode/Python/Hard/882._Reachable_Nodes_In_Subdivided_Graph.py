from collections import defaultdict
import heapq


class Solution:
    def reachableNodes(self, edges: list[list[int]], maxMoves: int, n: int) -> int:
        adj = defaultdict(list)

        for u, v, w in edges:
            adj[v].append((u, w + 1))
            adj[u].append((v, w + 1))

        dist = [float("inf")] * n

        dist[0] = 0

        h = [(0, 0)]
        ans = 1
        seen = set()

        while h:
            d, u = heapq.heappop(h)

            if d > dist[u]:
                continue

            for v, w in adj[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    if dist[v] <= maxMoves and v not in seen:
                        ans+=1
                        seen.add(v)

                    heapq.heappush(h, (dist[v], v))

        
        for u, v, w in edges:
            v1 = max(0, maxMoves - dist[u])
            v2 = max(0, maxMoves - dist[v])
            ans+= min(v1 + v2, w)

        return ans





s = Solution()
print(s.reachableNodes(edges = [[2,4,2],[3,4,5],[2,3,1],[0,2,1],[0,3,5]], maxMoves = 14, n = 5))