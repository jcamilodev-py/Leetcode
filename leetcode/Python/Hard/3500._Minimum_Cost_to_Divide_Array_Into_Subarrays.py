from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        pn = [nums[0]] * n
        pc = [cost[0]] * n

        for i in range(1, n):
            pn[i] = nums[i] + pn[i-1]
            pc[i] = cost[i] + pc[i-1]


        dp = [float("inf")] * n

        for i in range(n):
            for j in range(i+1):
                lc = pc[j-1] if j - 1 >= 0 else 0

                dp[i] = min(dp[i], (dp[j-1] if j - 1 >= 0 else 0) + pn[i] * (pc[i] - lc) + k * (pc[n-1] - lc))
        return dp[n-1] 



s = Solution()
print(s.minimumCost([3,1,4], cost = [4,6,6], k = 1))