from typing import List


class Solution:
    def maxRemovals(self, source: str, pattern: str, targetIndices: List[int]) -> int:

        n, m = len(source), len(pattern)
        seen = set(targetIndices)

        dp = [[0] * (m+1) for _ in range(n+1)]

        for i in range(1, m+1):
            dp[0][i] = float("-inf")

        for i in range(1, n+1):
                dp[i][0] = dp[i-1][0] + (1 if i-1 in seen else 0)

        for i in range(1, n+1):
             for j in range(1, m+1):
                       v1 = dp[i-1][j] + 1 if i-1 in seen else dp[i-1][j]
                       v2 = dp[i-1][j-1] if source[i-1] == pattern[j-1] else float("-inf")

                       dp[i][j] = max(v1, v2)
                       
        return dp[n][m]
                            



s = Solution()
print(s.maxRemovals(source = "abbaa", pattern = "aba", targetIndices = [0,1,2]))