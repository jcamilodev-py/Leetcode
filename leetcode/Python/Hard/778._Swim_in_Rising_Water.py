import heapq


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        seen = set()

        h = [(grid[0][0], 0, 0)]

        dir = [(1,0),(-1,0),(0,1),(0,-1)]

        while h:
            d, i, j = heapq.heappop(h)

            if (i,j) in seen:
                continue
            seen.add((i,j))

            if i == n-1 and j == m-1:
                return d

            for di, dj in dir:
                ni = i + di
                nj = j + dj

                if 0 <= ni < n and 0 <= nj < m and (ni, nj) not in seen:
                    heapq.heappush(h, (max(d, grid[ni][nj]),ni, nj))

        return -1


s = Solution()
print(s.swimInWater([[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]))