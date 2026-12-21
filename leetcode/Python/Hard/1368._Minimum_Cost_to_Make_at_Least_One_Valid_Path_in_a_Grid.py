import heapq


class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])

        dir = {1 : [0,1], 2: [0,-1], 3: [1,0], 4: [-1,0]}

        dist = [[float("inf")] * m for _ in range(n)]

        dist[0][0] = 0

        h = [(0, 0, 0)]

        while h:
            d, i, j = heapq.heappop(h)

            if i == n-1 and j == m-1:
                return d

            if d > dist[i][j]:
                continue

            for u in dir:
                dr, dc = dir[u]

                nei, nej = i + dr, j + dc

                if 0 <= nei < n and 0 <= nej < m:
                    c = 0 if grid[i][j] == u else 1
                    if c + d < dist[nei][nej]:
                        dist[nei][nej] = c + d
                        heapq.heappush(h, (d + c, nei, nej))
                

s = Solution()
print(s.minCost(grid = [[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]]))