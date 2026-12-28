import heapq


class Solution:
    def minimumWeight(self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int) -> int:

        adj1 = {i: [] for i in range(n)}
        adj2 = {i: [] for i in range(n)}

        for u, v, w in edges:
            adj1[u].append((v, w))
            adj2[v].append((u, w))

        def dijkstra(src, a):
            dist = [float("inf")] * n

            dist[src] = 0

            h = [(0, src)]

            while h:
                d, u = heapq.heappop(h)

                if d > dist[u]:
                    continue


                for v, w in a[u]:
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(h, (dist[v], v))
            return dist

        d1 = dijkstra(src1, adj1)
        d2 = dijkstra(src2, adj1)
        d3 = dijkstra(dest, adj2)

        ans = float("inf")

        for i in range(n):
            ans = min(ans, d1[i] + d2[i] + d3[i])

        return ans if ans != float("inf") else -1


s = Solution()
print(s.minimumWeight(n = 6, edges = [[0,2,2],[0,5,6],[1,0,3],[1,4,5],[2,1,1],[2,3,3],[2,3,4],[3,4,2],[4,5,1]], src1 = 0, src2 = 1, dest = 5))