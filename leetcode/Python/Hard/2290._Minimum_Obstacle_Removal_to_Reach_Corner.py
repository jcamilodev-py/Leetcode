from collections import deque


class Solution:
    def minimumObstacles(self, grid: list[list[int]]) -> int:

        n, m = len(grid), len(grid[0])

        dist = [[float("inf")] * m for _ in range(n)]

        dist[0][0] = 0

        d = deque([(0, 0, 0)]) # row, col, ans/cost

        while d:

            r, c, cost = d.popleft()

            if r == n-1 and c == m-1:
                return cost

            if cost > dist[r][c]:
                continue

            for dr, dj in [(0,1),(0,-1),(1,0),(-1,0)]:

                ner, nec = r + dr, c + dj

                if 0 <= ner < n and 0 <= nec < m:
                    ncost = 0 if grid[ner][nec] == 0 else 1

                    if cost + ncost < dist[ner][nec]:
                        dist[ner][nec] = cost + ncost

                        if ncost == 0:
                            d.appendleft((ner, nec, cost + ncost))
                        else:
                            d.append((ner, nec, cost + ncost))




s = Solution()
print(s.minimumObstacles([[0,1,1],[1,1,0],[1,1,0]]))