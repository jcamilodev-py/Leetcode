from typing import List


class Solution:
    def countPathsWithXorValue(self, grid: List[List[int]], k: int) -> int:
        mod = 10**9 + 7

        n = len(grid)
        m = len(grid[0])

        dp = [[0] * 16 for _ in range(m)]


        for i in range(n):
            for j in range(m):
                v = grid[i][j]
                current = [0] * 16

                if i == 0 and j == 0:
                    current[v] = 1

                else:
                    if i > 0:
                        for x in range(16):
                            current[x ^ v] += dp[j][x]

                    if j > 0:
                        for x in range(16):
                            current[x ^ v] += dp[j-1][x]

                    for x in range(16):
                        current[x] %= mod

                dp[j] = current

        return dp[m-1][k]


                

s = Solution()
print(s.countPathsWithXorValue(grid = [[2, 1, 5], [7, 10, 0], [12, 6, 4]], k = 11))