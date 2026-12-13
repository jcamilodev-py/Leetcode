from functools import lru_cache


class Solution:
    def minSideJumps(self, obstacles: list[int]) -> int:
        n = len(obstacles)
        @lru_cache
        def dp(point, lane):
            while point < n and obstacles[point] != lane:
                point+=1

            point-=1

            if point == n-1:
                return 0

            ans = float('inf')

            for i in (1,2,3):
                if obstacles[point] != i and obstacles[point+1] != i:
                    ans = min(ans, 1+dp(point+1, i))
            return ans

        return dp(0,2)





s = Solution()
print(s.minSideJumps([0,0,2,0,1,0]))