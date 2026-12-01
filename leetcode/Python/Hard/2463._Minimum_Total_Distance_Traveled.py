class Solution:
    def minimumTotalDistance(self, robot: list[int], factory: list[list[int]]) -> int:
        robot.sort()
        factory.sort()

        n, m = len(robot), len(factory)
        dp = [[0] * (m+1) for _ in range(n+1)]

        for i in range(1, n+1):
            dp[i][0] = float("inf")

        for i in range(1, n+1):
            for j in range(1, m+1):
                prev, limit = factory[j-1]
                dp[i][j] = dp[i][j-1]
                cost = 0
                for k in range(1, min(limit, i) + 1):
                    cost+=abs(robot[i-k] - prev)
                    dp[i][j] = min(dp[i][j], cost + dp[i-k][j-1])

        return dp[n][m]

s = Solution()
print(s.minimumTotalDistance([0,4,6], factory = [[2,2],[6,2]]))

""""
I wanted to make the problem a little more complex by adding an extra variable, which adds a cost per use of a factory
"""

""""
class Solution:
    def minimumTotalDistance(self, robot: list[int], factory: list[list[int]], fee: list[int]) -> int:
        dic = {}
        n, m = len(robot), len(factory)

        for i in range(m):
            dic[factory[i][0]] = fee[i]


        robot.sort()
        factory.sort()

        n, m = len(robot), len(factory)
        dp = [[0] * (m+1) for _ in range(n+1)]

        for i in range(1, n+1):
            dp[i][0] = float("inf")

        for i in range(1, n+1):
            for j in range(1, m+1):
                prev, limit = factory[j-1]
                dp[i][j] = dp[i][j-1]
                cost = 0
                for k in range(1, min(limit, i) + 1):
                    cost+=abs(robot[i-k] - prev)
                    dp[i][j] = min(dp[i][j], cost + dp[i-k][j-1] + dic[prev])

        return dp[n][m]

        

s = Solution()
print(s.minimumTotalDistance(robot   = [0, 10], factory = [[0, 2], [10, 1]], fee = [5, 0]))
"""